#!/usr/bin/env python3
"""Lightweight repository policy checks; not a substitute for SAST or secret scanning."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SOURCE_SUFFIXES = {".py", ".rs", ".go", ".js", ".jsx", ".ts", ".tsx", ".sh"}
SECRET_PATTERNS = [
    re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    re.compile(r"\bgh[pousr]_[A-Za-z0-9]{30,}\b"),
    re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    re.compile(r"\bsk-[A-Za-z0-9]{32,}\b"),
]
FORBIDDEN_ACCOUNT_LIFECYCLE = re.compile(
    r"\b(?:disable|delete|deactivate|close)_account\s*\(", re.IGNORECASE
)
NETWORK_IMPORT = re.compile(
    r"^\s*(?:import\s+(?:requests|httpx|urllib|socket)|from\s+(?:requests|httpx|urllib|socket)\s+import)",
    re.MULTILINE,
)
errors = []
for path in ROOT.rglob("*"):
    if not path.is_file() or ".git" in path.parts:
        continue
    rel = path.relative_to(ROOT).as_posix()
    if path.suffix.lower() in SOURCE_SUFFIXES:
        try:
            content = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for pattern in SECRET_PATTERNS:
            if pattern.search(content):
                errors.append(f"{rel}: possible hard-coded secret detected")
                break
        if FORBIDDEN_ACCOUNT_LIFECYCLE.search(content):
            errors.append(f"{rel}: broker account lifecycle operation is prohibited")
        if (rel.startswith("strategies/") or rel.startswith("python/strategies/")) and NETWORK_IMPORT.search(content):
            errors.append(f"{rel}: strategy worker must use approved SDK ports, not direct network clients")

    if path.name.startswith(".env") and path.name != ".env.example":
        errors.append(f"{rel}: environment files must not be committed")

if errors:
    print("\n".join(errors))
    sys.exit(1)
print("Repository policy checks passed. Note: this lightweight guard is not SAST, DAST, dependency scanning or a full secret scanner.")
