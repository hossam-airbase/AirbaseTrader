#!/usr/bin/env python3
"""Require a structured change-impact record for engineering pull requests."""
import json
import os
from pathlib import Path
import subprocess
import sys

event_path = os.environ.get("GITHUB_EVENT_PATH")
if not event_path or not Path(event_path).is_file():
    print("PR impact check skipped: no GitHub event payload.")
    raise SystemExit(0)

event = json.loads(Path(event_path).read_text(encoding="utf-8"))
pr = event.get("pull_request")
if not pr:
    print("PR impact check skipped: event is not a pull_request.")
    raise SystemExit(0)

base_ref = pr.get("base", {}).get("ref", "main")
body = pr.get("body") or ""
fetch = subprocess.run(
    ["git", "fetch", "origin", base_ref, "--depth=1"],
    text=True, capture_output=True
)
if fetch.returncode != 0:
    print(fetch.stderr)
    raise SystemExit("Unable to fetch PR base branch for change-impact validation.")

diff = subprocess.run(
    ["git", "diff", "--name-only", f"origin/{base_ref}...HEAD"],
    text=True, capture_output=True
)
if diff.returncode != 0:
    print(diff.stderr)
    raise SystemExit("Unable to calculate PR changed-file set.")

changed = [line.strip() for line in diff.stdout.splitlines() if line.strip()]
impact_prefixes = (
    "docs/", "src/", "services/", "python/", "rust/", "apps/",
    "strategies/", "database/", "contracts/", "scripts/", ".github/"
)
requires_impact = any(
    path.startswith(impact_prefixes) or path in ("pyproject.toml", "Cargo.toml", "package.json")
    for path in changed
)
if not requires_impact:
    print("PR impact check passed: no governed engineering paths changed.")
    raise SystemExit(0)

normalized = body.casefold()
required = (
    "## change impact",
    "change id:",
    "reason:",
    "requirements:",
    "architecture / diagrams:",
    "services / apis / events / schemas:",
    "state machines / risk / security:",
    "ui / runbooks / help:",
    "tests / evidence:",
    "compatibility / rollout / rollback:",
    "assumptions / approvals:",
)
missing = [item for item in required if item not in normalized]
if missing:
    print("Missing required PR change-impact fields:")
    for item in missing:
        print(f"- {item}")
    raise SystemExit(1)

print(f"PR change-impact validation passed for {len(changed)} changed files.")
