#!/usr/bin/env python3
"""Lightweight repository documentation integrity checks; no third-party packages."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = [
    "README.md",
    "CONTRIBUTING.md",
    "docs/README.md",
    "docs/requirements/SRS.md",
    "docs/architecture/SAD.md",
    "docs/architecture/C4.md",
    "docs/architecture/DOMAIN-MODEL.md",
    "docs/architecture/ADRs.md",
    "docs/architecture/TECHNOLOGY.md",
    "docs/data/DATA-ARCHITECTURE.md",
    "docs/interfaces/EVENT-CONTRACTS.md",
    "docs/broker/CAPITAL-COM.md",
    "docs/trading/EXECUTION.md",
    "docs/trading/RISK-ITME.md",
    "docs/frontend/UI-ARCHITECTURE.md",
    "docs/governance/TRACEABILITY.md",
    "docs/roadmap/ROADMAP.md",
]
errors = []
for item in REQUIRED:
    if not (ROOT / item).is_file():
        errors.append(f"Missing required document: {item}")

link_pattern = re.compile(r"!?(?:\[[^\]]*\])\(([^)]+)\)")
for md in ROOT.rglob("*.md"):
    if ".git" in md.parts:
        continue
    text = md.read_text(encoding="utf-8")
    for target in link_pattern.findall(text):
        target = target.strip().split()[0].strip("<>")
        if not target or target.startswith(("https://", "http://", "mailto:", "#")):
            continue
        path = target.split("#", 1)[0]
        if not path:
            continue
        resolved = (md.parent / path).resolve()
        if not resolved.exists():
            errors.append(f"{md.relative_to(ROOT)}: broken local link: {target}")

if errors:
    print("\n".join(errors))
    sys.exit(1)
print(f"Documentation integrity passed: {len(REQUIRED)} required files present.")
