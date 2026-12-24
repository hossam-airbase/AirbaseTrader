#!/usr/bin/env python3
"""Route/catalogue/schema-level compatibility gates against the PR base commit.

This checks public route and logical entity/event catalogue compatibility. It
does not claim payload-level compatibility until machine-readable schemas exist.
"""
import json
import os
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
event_path = os.environ.get("GITHUB_EVENT_PATH")
if not event_path or not Path(event_path).is_file():
    print("Contract compatibility check skipped: no GitHub event payload.")
    raise SystemExit(0)

event = json.loads(Path(event_path).read_text(encoding="utf-8"))
pr = event.get("pull_request")
if not pr:
    print("Contract compatibility check skipped: event is not a pull_request.")
    raise SystemExit(0)

base_sha = pr.get("base", {}).get("sha")
if not base_sha:
    raise SystemExit("PR base SHA is missing from GitHub event payload.")

def git_show(path):
    result = subprocess.run(
        ["git", "show", f"{base_sha}:{path}"],
        text=True, capture_output=True
    )
    return result.stdout if result.returncode == 0 else None

def semver(text, label):
    match = re.search(r"\*\*Version:\*\*\s*(\d+)\.(\d+)\.(\d+)", text or "")
    if not match:
        return None
    return tuple(int(part) for part in match.groups())

def routes(text):
    pattern = re.compile(r"^\|\s*(GET|POST|PUT|PATCH|DELETE)\s*\|\s*(/[^|]+)\|", re.MULTILINE)
    return {(method, path.strip()) for method, path in pattern.findall(text or "")}

def events(text):
    pattern = re.compile(
        r"^\|\s*(AIR-EVT-[A-Z]+-\d{3})\s*\|\s*\x60([^\x60]+)\x60\s*\|\s*\x60(\d+\.\d+\.\d+(?:-[0-9A-Za-z.-]+)?)\x60\s*\|",
        re.MULTILINE
    )
    return {contract_id: (event_type, tuple(int(x) for x in version.split("-", 1)[0].split(".")))
            for contract_id, event_type, version in pattern.findall(text or "")}

def schema_entities(text):
    section = re.search(r"## 3\. Logical entities(.*?)(?:\n## |\Z)", text or "", re.DOTALL)
    if not section:
        return set()
    found = set()
    for line in section.group(1).splitlines():
        if not line.startswith("|") or line.startswith("| Table") or line.startswith("|---"):
            continue
        cols = [part.strip() for part in line.strip("|").split("|")]
        if cols and cols[0]:
            found.add(cols[0])
    return found

def require_major_bump(old, new, what):
    if old is None:
        print(f"BASELINE BOOTSTRAP: no prior semantic version for {what}; current version establishes first controlled baseline.")
        return
    if new is None or new[0] <= old[0]:
        errors.append(f"Breaking {what} change requires a MAJOR version increase (base={old}, current={new}).")

def require_forward_bump(old, new, what):
    if old is None:
        print(f"BASELINE BOOTSTRAP: no prior semantic version for {what}; current version establishes first controlled baseline.")
        return
    if new is None or new <= old:
        errors.append(f"Additive {what} change requires a MINOR or MAJOR version increase (base={old}, current={new}).")

errors = []
# Public API route compatibility.
api_path = "docs/interfaces/API-CONTRACTS.md"
base_api = git_show(api_path)
current_api = (ROOT / api_path).read_text(encoding="utf-8")
if base_api is not None:
    old_routes, new_routes = routes(base_api), routes(current_api)
    removed, added = old_routes - new_routes, new_routes - old_routes
    old_version, new_version = semver(base_api, "API"), semver(current_api, "API")
    if removed:
        require_major_bump(old_version, new_version, f"public API routes removed/renamed {sorted(removed)}")
    elif added:
        require_forward_bump(old_version, new_version, f"public API routes added {sorted(added)}")
    print(f"API route compatibility: {len(removed)} removed, {len(added)} added.")

# Event type and per-event schema compatibility.
event_path = "docs/interfaces/EVENT-CONTRACTS.md"
base_events_text = git_show(event_path)
current_events_text = (ROOT / event_path).read_text(encoding="utf-8")
if base_events_text is not None:
    old_events, new_events = events(base_events_text), events(current_events_text)
    old_types = {value[0] for value in old_events.values()}
    new_types = {value[0] for value in new_events.values()}
    removed_types, added_types = old_types - new_types, new_types - old_types
    removed_ids, added_ids = old_events.keys() - new_events.keys(), new_events.keys() - old_events.keys()
    old_version, new_version = semver(base_events_text, "event catalogue"), semver(current_events_text, "event catalogue")
    if removed_types or removed_ids:
        require_major_bump(old_version, new_version, f"event types/contract IDs removed or renamed; types={sorted(removed_types)}, IDs={sorted(removed_ids)}")
    elif added_types or added_ids:
        require_forward_bump(old_version, new_version, f"event types/contract IDs added; types={sorted(added_types)}, IDs={sorted(added_ids)}")
    for contract_id in old_events.keys() & new_events.keys():
        old_type, old_schema = old_events[contract_id]
        new_type, new_schema = new_events[contract_id]
        if old_type != new_type:
            require_major_bump(old_version, new_version, f"event identity changed for {contract_id}")
        elif new_schema < old_schema:
            errors.append(f"{contract_id}: event schema version regressed from {old_schema} to {new_schema}")
        elif new_schema != old_schema and new_version is not None and old_version is not None and new_version <= old_version:
            errors.append(f"{contract_id}: event schema changed without event catalogue version increase")
    print(f"Event catalogue compatibility: {len(removed_types)} removed/renamed, {len(added_types)} added; {len(new_events)} registered.")

# Logical database entity compatibility.
schema_path = "docs/data/SCHEMA-SPECIFICATION.md"
base_schema = git_show(schema_path)
current_schema = (ROOT / schema_path).read_text(encoding="utf-8")
if base_schema is not None:
    old_entities, new_entities = schema_entities(base_schema), schema_entities(current_schema)
    removed_entities, added_entities = old_entities - new_entities, new_entities - old_entities
    old_version, new_version = semver(base_schema, "database schema"), semver(current_schema, "database schema")
    if removed_entities:
        require_major_bump(old_version, new_version, f"database entities removed/renamed {sorted(removed_entities)}")
    elif added_entities:
        require_forward_bump(old_version, new_version, f"database entities added {sorted(added_entities)}")
    print(f"Logical schema compatibility: {len(removed_entities)} removed/renamed, {len(added_entities)} added.")

if errors:
    print("\n".join(errors))
    raise SystemExit(1)

print("Contract catalogue compatibility checks passed. Payload-level schema compatibility remains a separate pending gate until OpenAPI/JSON Schema baselines are approved.")
