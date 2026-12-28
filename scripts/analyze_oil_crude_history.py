#!/usr/bin/env python3
"""Offline normalization and descriptive research for Capital.com OIL_CRUDE JSONL artifacts.

No network access, broker credentials, order methods or trade execution.
Mid OHLC is a derived analytical proxy: (bid + ask) / 2 for each OHLC field.
"""
from __future__ import annotations

import argparse
import csv
import json
import math
import statistics
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path


def parse_time(value: str) -> datetime:
    dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt.astimezone(timezone.utc)


def pct(values, p):
    if not values:
        return None
    xs = sorted(values)
    pos = (len(xs) - 1) * p
    lo, hi = math.floor(pos), math.ceil(pos)
    if lo == hi:
        return xs[lo]
    return xs[lo] * (hi - pos) + xs[hi] * (pos - lo)


def ema(values, period):
    alpha = 2.0 / (period + 1.0)
    out, state = [], None
    for value in values:
        state = value if state is None else alpha * value + (1.0 - alpha) * state
        out.append(state)
    return out


def load_bars(path):
    rows = []
    for line_no, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        wrapper = json.loads(line)
        bar = wrapper["broker_bar"]
        stamp = parse_time(bar["snapshotTimeUTC"])
        fields = {}
        for key in ("openPrice", "highPrice", "lowPrice", "closePrice"):
            pair = bar[key]
            bid, ask = float(pair["bid"]), float(pair["ask"])
            if not math.isfinite(bid) or not math.isfinite(ask) or ask < bid:
                raise ValueError(f"{path}:{line_no}: invalid {key} bid/ask")
            fields[key] = {"bid": bid, "ask": ask, "mid": (bid + ask) / 2.0}
        rows.append({
            "time": stamp,
            "open": fields["openPrice"]["mid"],
            "high": fields["highPrice"]["mid"],
            "low": fields["lowPrice"]["mid"],
            "close": fields["closePrice"]["mid"],
            "bid_close": fields["closePrice"]["bid"],
            "ask_close": fields["closePrice"]["ask"],
            "spread_close": fields["closePrice"]["ask"] - fields["closePrice"]["bid"],
            "volume": bar.get("lastTradedVolume"),
        })
    rows.sort(key=lambda r: r["time"])
    return rows


def analyze(path, outdir):
    resolution = path.stem.replace("OIL_CRUDE_", "")
    rows = load_bars(path)
    if not rows:
        return {"resolution": resolution, "bars": 0, "status": "EMPTY"}

    unique, duplicates = [], 0
    by_time = {}
    conflicts = 0
    conflict_times = set()
    for row in rows:
        key = row["time"].isoformat()
        if key in by_time:
            duplicates += 1
            if by_time[key] != row:
                conflicts += 1
                conflict_times.add(key)
            continue
        by_time[key] = row
        unique.append(row)
    # Conflicting broker observations at one timestamp are quarantined from
    # canonical feature calculations; the raw JSONL remains unchanged.
    rows = [row for row in unique if row["time"].isoformat() not in conflict_times]

    closes = [r["close"] for r in rows]
    trs, returns = [], []
    prev_close = None
    for row in rows:
        tr = row["high"] - row["low"]
        if prev_close is not None:
            tr = max(tr, abs(row["high"] - prev_close), abs(row["low"] - prev_close))
            if prev_close > 0 and row["close"] > 0:
                returns.append(math.log(row["close"] / prev_close))
        trs.append(tr)
        prev_close = row["close"]

    atr = []
    period = 14
    for i in range(len(trs)):
        window = trs[max(0, i - period + 1):i + 1]
        atr.append(sum(window) / len(window))
    ema_fast, ema_slow = ema(closes, 9), ema(closes, 21)

    normalized = outdir / f"{path.stem}_normalized.csv"
    fields = ["timestamp_utc", "open_mid", "high_mid", "low_mid", "close_mid",
              "close_bid", "close_ask", "close_spread", "last_traded_volume",
              "true_range", "atr14_sma", "ema9", "ema21", "log_return"]
    with normalized.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=fields)
        writer.writeheader()
        for i, row in enumerate(rows):
            writer.writerow({
                "timestamp_utc": row["time"].isoformat(),
                "open_mid": row["open"], "high_mid": row["high"],
                "low_mid": row["low"], "close_mid": row["close"],
                "close_bid": row["bid_close"], "close_ask": row["ask_close"],
                "close_spread": row["spread_close"], "last_traded_volume": row["volume"],
                "true_range": trs[i], "atr14_sma": atr[i],
                "ema9": ema_fast[i], "ema21": ema_slow[i],
                "log_return": "" if i == 0 or row["close"] <= 0 or rows[i-1]["close"] <= 0 else math.log(row["close"] / rows[i-1]["close"]),
            })

    gaps = []
    for a, b in zip(rows, rows[1:]):
        delta = (b["time"] - a["time"]).total_seconds()
        if delta > 1.5 * max(60, resolution_seconds(resolution)):
            gaps.append({"from": a["time"].isoformat(), "to": b["time"].isoformat(),
                         "seconds": delta})

    spreads = [r["spread_close"] for r in rows]
    spread_pct = [10000.0 * s / r["close"] for s, r in zip(spreads, rows) if r["close"] > 0]
    hour_stats = defaultdict(list)
    for r in rows:
        hour_stats[r["time"].hour].append(r["spread_close"])

    report = {
        "resolution": resolution,
        "status": "DESCRIPTIVE_ONLY",
        "bars": len(rows),
        "first_utc": rows[0]["time"].isoformat(),
        "last_utc": rows[-1]["time"].isoformat(),
        "exact_or_timestamp_duplicates": duplicates,
        "same_timestamp_conflicts": conflicts,
        "gap_count": len(gaps),
        "largest_gap_seconds": max((g["seconds"] for g in gaps), default=0),
        "gaps_sample": gaps[:100],
        "close_spread": {
            "mean": statistics.fmean(spreads),
            "p50": pct(spreads, .50), "p90": pct(spreads, .90),
            "p95": pct(spreads, .95), "p99": pct(spreads, .99),
        },
        "spread_bps": {
            "p50": pct(spread_pct, .50), "p90": pct(spread_pct, .90),
            "p95": pct(spread_pct, .95), "p99": pct(spread_pct, .99),
        },
        "return_log_std": statistics.stdev(returns) if len(returns) > 1 else None,
        "nonpositive_close_count": sum(1 for r in rows if r["close"] <= 0),
        "atr14_mean": statistics.fmean(atr),
        "spread_by_utc_hour_mean": {
            str(k): statistics.fmean(v) for k, v in sorted(hour_stats.items())
        },
        "normalized_csv": normalized.name,
        "limitations": [
            "Mid OHLC is a derived analytical proxy, not an executable price.",
            "Historical candles do not reconstruct intrabar tick paths or actual fills.",
            "UTC-hour buckets are descriptive only; broker session calendar and DST mapping remain unverified.",
            "ATR14 is a simple rolling mean of true range, not Wilder smoothing.",
            "Log returns are omitted when either adjacent midpoint close is non-positive; crude oil can exhibit unusual/negative-price episodes in some reference markets.",
            "No strategy parameters are optimized and no profitability claim is made.",
        ],
    }
    return report


def resolution_seconds(res):
    return {"MINUTE": 60, "MINUTE_5": 300, "MINUTE_15": 900,
            "MINUTE_30": 1800, "HOUR": 3600, "HOUR_4": 14400,
            "DAY": 86400, "WEEK": 604800}[res]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", required=True, help="Directory containing downloaded JSONL files")
    ap.add_argument("--output", default="oil-crude-analysis")
    args = ap.parse_args()
    src, out = Path(args.input), Path(args.output)
    out.mkdir(parents=True, exist_ok=True)
    reports = []
    for path in sorted(src.glob("OIL_CRUDE_*.jsonl")):
        reports.append(analyze(path, out))
    summary = {"dataset": "CAPITAL_OIL_CRUDE", "generated_at": datetime.now(timezone.utc).isoformat(),
               "reports": reports}
    (out / "analysis-summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(json.dumps({"status": "completed", "resolutions": len(reports),
                      "summary": "analysis-summary.json"}, indent=2))


if __name__ == "__main__":
    main()
