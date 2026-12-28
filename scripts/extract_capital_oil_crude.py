#!/usr/bin/env python3
"""Protected, read-only Capital.com DEMO OIL_CRUDE historical extractor.

Network allowlist: POST /session (authentication only), GET /accounts,
GET /session, GET /prices/OIL_CRUDE. No broker mutation methods exist.
Raw candle payloads are preserved; no price-side or schema assumptions are made.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

BASE = "https://demo-api-capital.backend-capital.com"
EPIC = "OIL_CRUDE"
ALLOWED_GET = {"/api/v1/accounts", "/api/v1/session"}
ALLOWED_PRICE_PREFIX = "/api/v1/prices/OIL_CRUDE"
MAX_BARS = 1000
SPLIT_THRESHOLD = 950
RESOLUTIONS = {"MINUTE", "MINUTE_5", "MINUTE_15", "MINUTE_30",
               "HOUR", "HOUR_4", "DAY", "WEEK"}


def utc(value: str) -> datetime:
    parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=timezone.utc)
    return parsed.astimezone(timezone.utc)


def iso(value: datetime) -> str:
    return value.astimezone(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "")


class DemoReadOnlyClient:
    def __init__(self) -> None:
        self.api_key = os.environ["CAP_API_KEY"]
        self.identifier = os.environ["CAP_IDENTIFIER"]
        self.password = os.environ.get("CAP_API_PASSWORD") or os.environ["CAP_PASSWORD"]
        if os.environ.get("CAP_ENV", "").lower() != "demo":
            raise RuntimeError("CAP_ENV must equal demo; refusing non-DEMO environment")
        self.cst = None
        self.security_token = None
        self.last_request = 0.0

    def request(self, method: str, path: str, body=None):
        # Defense in depth: reject all paths/methods except session bootstrap and GET reads.
        parsed = urllib.parse.urlsplit(path)
        clean_path = parsed.path
        if method == "POST":
            if clean_path != "/api/v1/session":
                raise RuntimeError("Blocked non-authentication POST")
        elif method == "GET":
            if clean_path not in ALLOWED_GET and clean_path != ALLOWED_PRICE_PREFIX:
                raise RuntimeError("Blocked GET path")
        else:
            raise RuntimeError("Blocked HTTP method")

        # Keep below the documented per-endpoint rate limit.
        delay = 0.25 - (time.monotonic() - self.last_request)
        if delay > 0:
            time.sleep(delay)

        headers = {"Accept": "application/json", "X-CAP-API-KEY": self.api_key}
        if self.cst and self.security_token:
            headers["CST"] = self.cst
            headers["X-SECURITY-TOKEN"] = self.security_token
        data = None
        if body is not None:
            headers["Content-Type"] = "application/json"
            data = json.dumps(body).encode("utf-8")

        req = urllib.request.Request(BASE + path, data=data, headers=headers, method=method)
        self.last_request = time.monotonic()
        try:
            with urllib.request.urlopen(req, timeout=30) as response:
                payload = response.read()
                if method == "POST":
                    self.cst = response.headers.get("CST")
                    self.security_token = response.headers.get("X-SECURITY-TOKEN")
                return json.loads(payload.decode("utf-8")) if payload else {}
        except urllib.error.HTTPError as exc:
            # Never print headers, request body, credentials or session tokens.
            if exc.code == 429:
                raise RuntimeError("Capital.com rate limit reached; rerun later") from None
            raise RuntimeError(f"Capital.com read/auth request failed: HTTP {exc.code}") from None

    def authenticate_and_verify_scope(self, selected_account_id: str):
        self.request("POST", "/api/v1/session", {
            "identifier": self.identifier,
            "password": self.password,
            "encryptedPassword": False,
        })
        if not self.cst or not self.security_token:
            raise RuntimeError("Session response did not provide required token headers")

        accounts = self.request("GET", "/api/v1/accounts")
        rows = accounts.get("accounts", []) if isinstance(accounts, dict) else []
        account_ids = {str(row.get("accountId")) for row in rows if row.get("accountId")}
        if selected_account_id not in account_ids:
            raise RuntimeError("Operator-selected account was not found in DEMO account list")

        session = self.request("GET", "/api/v1/session")
        active = session.get("accountId") or session.get("currentAccountId")
        if not active or str(active) != selected_account_id:
            raise RuntimeError(
                "Active broker session account does not match selected account. "
                "No account switch was attempted; select the intended DEMO account "
                "in Capital.com and rerun."
            )
        return hashlib.sha256(selected_account_id.encode()).hexdigest()


def extract_window(client, resolution, start, end, output, seen, stats, depth=0):
    params = urllib.parse.urlencode({
        "resolution": resolution,
        "max": MAX_BARS,
        "from": iso(start),
        "to": iso(end),
    })
    payload = client.request("GET", ALLOWED_PRICE_PREFIX + "?" + params)
    bars = payload.get("prices", []) if isinstance(payload, dict) else []
    if not isinstance(bars, list):
        raise RuntimeError("Unexpected historical response schema; raw response not normalized")

    # A full/near-full page may be truncated. Split the interval recursively.
    if len(bars) >= SPLIT_THRESHOLD and (end - start).total_seconds() > 60 and depth < 32:
        midpoint = start + (end - start) / 2
        if midpoint <= start or midpoint >= end:
            raise RuntimeError("Cannot safely split saturated historical window")
        extract_window(client, resolution, start, midpoint, output, seen, stats, depth + 1)
        extract_window(client, resolution, midpoint, end, output, seen, stats, depth + 1)
        return

    for bar in bars:
        # Preserve original broker record; snapshotTimeUTC is used only as a dedupe hint.
        stamp = bar.get("snapshotTimeUTC") or bar.get("snapshotTime")
        key = (resolution, str(stamp), json.dumps(bar, sort_keys=True, separators=(",", ":")))
        if key in seen:
            stats["duplicates"] += 1
            continue
        seen.add(key)
        output.write(json.dumps({
            "source": "CAPITAL_COM_DEMO",
            "epic": EPIC,
            "resolution": resolution,
            "retrieved_at": datetime.now(timezone.utc).isoformat(),
            "broker_bar": bar,
        }, separators=(",", ":")) + "\n")
        stats["bars"] += 1
    stats["windows"] += 1
    if len(bars) >= MAX_BARS:
        stats["saturated_windows"] += 1


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--account-id", required=True,
                        help="Exact operator-selected DEMO account ID; no auto-selection")
    parser.add_argument("--from", dest="start", required=True, help="UTC ISO timestamp or auto (probe backward to discover retention)")
    parser.add_argument("--to", dest="end", required=True, help="UTC ISO timestamp")
    parser.add_argument("--resolutions", default="MINUTE,MINUTE_5,MINUTE_15,MINUTE_30,HOUR,HOUR_4,DAY,WEEK")
    parser.add_argument("--output", default="oil-crude-extract")
    args = parser.parse_args()

    end = utc(args.end)
    auto_from = args.start.strip().lower() == "auto"
    start = None if auto_from else utc(args.start)
    if start is not None and start >= end:
        raise SystemExit("--from must be earlier than --to")
    resolutions = [x.strip().upper() for x in args.resolutions.split(",") if x.strip()]
    if not resolutions or any(x not in RESOLUTIONS for x in resolutions):
        raise SystemExit("Unsupported resolution requested")

    outdir = Path(args.output)
    outdir.mkdir(parents=True, exist_ok=True)
    client = DemoReadOnlyClient()
    account_fingerprint = client.authenticate_and_verify_scope(args.account_id)

    manifest = {
        "dataset": "CAPITAL_OIL_CRUDE",
        "epic": EPIC,
        "environment": "DEMO",
        "account_fingerprint_sha256": account_fingerprint,
        "requested_from_utc": "AUTO_RETENTION_PROBE" if auto_from else start.isoformat(),
        "requested_to_utc": end.isoformat(),
        "resolutions": resolutions,
        "method_allowlist": ["POST /api/v1/session (authentication only)", "GET /api/v1/accounts",
                             "GET /api/v1/session", "GET /api/v1/prices/OIL_CRUDE"],
        "created_at": datetime.now(timezone.utc).isoformat(),
        "results": {},
        "limitations": [
            "Broker response records are preserved without assuming OHLC price-side semantics.",
            "No missing bars are synthesized.",
            "AUTO mode probes backwards by bounded blocks until three consecutive empty blocks or a 15-year safety ceiling; this is an empirical candidate retention boundary, not a guarantee of complete broker history.",
            "No account switching or trading endpoints are called.",
            "Broker API retention and complete historical availability must be measured.",
        ],
    }

    block_days = {
        "MINUTE": 1, "MINUTE_5": 2, "MINUTE_15": 5, "MINUTE_30": 10,
        "HOUR": 20, "HOUR_4": 80, "DAY": 400, "WEEK": 2500,
    }
    for resolution in resolutions:
        stats = {"bars": 0, "windows": 0, "duplicates": 0,
                 "saturated_windows": 0, "empty_windows": 0,
                 "timestamp_conflicts": 0}
        seen = set()
        path = outdir / f"OIL_CRUDE_{resolution}.jsonl"
        with path.open("w", encoding="utf-8") as handle:
            if not auto_from:
                extract_window(client, resolution, start, end, handle, seen, stats)
            else:
                # Empirically probe backwards in bounded blocks. Three consecutive
                # empty blocks mark a candidate retention boundary, not proof that
                # the broker has no older data. A 15-year ceiling prevents runaway scans.
                cursor = end
                empty_streak = 0
                earliest_nonempty = None
                oldest_scan = end - timedelta(days=365 * 15)
                block = timedelta(days=block_days[resolution])
                while cursor > oldest_scan and empty_streak < 3:
                    left = max(oldest_scan, cursor - block)
                    before = stats["bars"]
                    extract_window(client, resolution, left, cursor, handle, seen, stats)
                    added = stats["bars"] - before
                    if added == 0:
                        empty_streak += 1
                        stats["empty_windows"] += 1
                    else:
                        empty_streak = 0
                        earliest_nonempty = left
                    cursor = left
                stats["retention_probe_stopped_at_utc"] = cursor.isoformat()
                stats["retention_boundary_confidence"] = (
                    "CANDIDATE_AFTER_THREE_EMPTY_BLOCKS" if empty_streak >= 3
                    else "15_YEAR_SCAN_CEILING_REACHED"
                )
                stats["earliest_nonempty_block_start_utc"] = (
                    earliest_nonempty.isoformat() if earliest_nonempty else None
                )
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        stats.update({"file": path.name, "sha256": digest, "bytes": path.stat().st_size})
        manifest["results"][resolution] = stats

    (outdir / "manifest.json").write_text(
        json.dumps(manifest, indent=2), encoding="utf-8"
    )
    print(json.dumps({
        "status": "completed",
        "epic": EPIC,
        "environment": "DEMO",
        "resolutions": {k: v["bars"] for k, v in manifest["results"].items()},
        "manifest": "manifest.json",
    }, indent=2))


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"EXTRACTION_FAILED: {type(exc).__name__}: {exc}", file=sys.stderr)
        sys.exit(1)
