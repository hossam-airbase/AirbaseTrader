#!/usr/bin/env python3
"""Dependency-free repository documentation presence and local-link checks."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = [
    "README.md", "agent.md", "CONTRIBUTING.md", "SECURITY.md",
    "docs/README.md", "docs/PROJECT-COMPLETENESS-REVIEW.md",
    "docs/MASTER-ENGINEERING-MANDATE.md", "docs/requirements/SRS.md",
    "docs/architecture/SAD.md", "docs/architecture/C4.md",
    "docs/architecture/DOMAIN-MODEL.md", "docs/architecture/ADRs.md",
    "docs/architecture/TECHNOLOGY.md",
    "docs/architecture/DEPLOYMENT-AND-ENVIRONMENTS.md",
    "docs/data/DATA-ARCHITECTURE.md", "docs/data/SCHEMA-SPECIFICATION.md",
    "docs/interfaces/API-CONTRACTS.md", "docs/interfaces/EVENT-CONTRACTS.md",
    "docs/broker/CAPITAL-COM.md", "docs/broker/CAPITAL-COM-CAPABILITY-MATRIX.md",
    "docs/trading/EXECUTION.md", "docs/trading/RISK-ITME.md",
    "docs/trading/PORTFOLIO-ACCOUNTING.md",
    "docs/frontend/UI-ARCHITECTURE.md", "docs/frontend/DESIGN-SYSTEM.md",
    "docs/ai/AI-GOVERNANCE.md", "docs/security/THREAT-MODEL.md",
    "docs/operations/OPERATIONS-AND-INCIDENT-RUNBOOKS.md",
    "docs/operations/RELEASE-AND-REAL-CAPITAL-GATES.md",
    "docs/governance/TRACEABILITY.md", "docs/roadmap/ROADMAP.md",
]
errors = []
for item in REQUIRED:
    if not (ROOT / item).is_file():
        errors.append(f"Missing required document: {item}")

link_pattern = re.compile(r"!?(?:\[[^\]]*\])\(([^)]+)\)")
for md in ROOT.rglob("*.md"):
    if ".git" in md.parts:
        continue
    content = md.read_text(encoding="utf-8")
    for target in link_pattern.findall(content):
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
print(f"Documentation integrity passed: {len(REQUIRED)} required files present; local links resolved.")
