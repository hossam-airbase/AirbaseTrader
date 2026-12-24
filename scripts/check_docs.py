#!/usr/bin/env python3
"""Dependency-free repository documentation integrity and semantic governance checks.

This static validator reports payload-level compatibility as pending until approved
machine-readable OpenAPI/JSON Schema baselines exist. It never claims a proposed
human-readable contract is implemented or runtime-verified.
"""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = [
    "README.md", "agent.md", "CONTRIBUTING.md", "SECURITY.md",
    "docs/README.md", "docs/PROJECT-COMPLETENESS-REVIEW.md",
    "docs/MASTER-ENGINEERING-MANDATE.md", "docs/requirements/SRS.md",
    "docs/requirements/ENGINE-REQUIREMENTS.md",
    "docs/backend/SERVICE-AND-MODULE-SPECIFICATIONS.md",
    "docs/architecture/SAD.md", "docs/architecture/C4.md",
    "docs/architecture/DOMAIN-MODEL.md", "docs/architecture/ADRs.md",
    "docs/architecture/TECHNOLOGY.md",
    "docs/architecture/DEPLOYMENT-AND-ENVIRONMENTS.md",
    "docs/data/DATA-ARCHITECTURE.md", "docs/data/SCHEMA-SPECIFICATION.md",
    "docs/interfaces/API-CONTRACTS.md", "docs/interfaces/EVENT-CONTRACTS.md",
    "docs/engineering/DOCUMENTATION-GOVERNANCE.md",
    "docs/governance/GLOSSARY.md", "docs/governance/CONTRACT-REGISTRY.md",
    "docs/governance/INTERFACE-BOUNDARY-REGISTRY.md",
    "docs/backend/SERVICE-AND-MODULE-SPECIFICATIONS.md",
    "docs/governance/TRACEABILITY.md",
    "docs/trading/ORDER-LIFECYCLE-STATE-MACHINES.md",
    "docs/broker/CAPITAL-COM.md", "docs/broker/CAPITAL-COM-CAPABILITY-MATRIX.md",
    "docs/trading/EXECUTION.md", "docs/trading/RISK-ITME.md",
    "docs/trading/PORTFOLIO-ACCOUNTING.md",
    "docs/quality/VALIDATION-STRATEGY.md", "docs/quality/BROKER-TESTING-DEPLOYMENT-SPEC.md",
    "docs/frontend/UI-ARCHITECTURE.md", "docs/frontend/DESIGN-SYSTEM.md",
    "docs/ai/AI-GOVERNANCE.md", "docs/security/THREAT-MODEL.md",
    "docs/operations/OPERATIONS-AND-INCIDENT-RUNBOOKS.md",
    "docs/operations/RELEASE-AND-REAL-CAPITAL-GATES.md",
    "docs/roadmap/ROADMAP.md", "scripts/check_contract_compatibility.py", "scripts/check_doc_impact.py",
]
CONTROLLED_METADATA = [
    "docs/engineering/DOCUMENTATION-GOVERNANCE.md",
    "docs/governance/GLOSSARY.md",
    "docs/governance/CONTRACT-REGISTRY.md",
    "docs/governance/INTERFACE-BOUNDARY-REGISTRY.md",
    "docs/governance/DOCUMENTATION-CONSISTENCY-REVIEW-2026-12-24.md",
    "docs/interfaces/API-CONTRACTS.md",
    "docs/interfaces/EVENT-CONTRACTS.md",
    "docs/data/SCHEMA-SPECIFICATION.md",
    "docs/trading/ORDER-LIFECYCLE-STATE-MACHINES.md",
]
REQUIRED_METADATA = ("Document ID", "Version", "Status", "Owner", "Last reviewed", "Applicable baseline")
errors = []
notices = []

for item in sorted(set(REQUIRED)):
    if not (ROOT / item).is_file():
        errors.append(f"Missing required document: {item}")

# Local Markdown links.
link_pattern = re.compile(r"!?(?:\[[^\]]*\])\(([^)]+)\)")
for md in ROOT.rglob("*.md"):
    if ".git" in md.parts:
        continue
    try:
        content = md.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        errors.append(f"{md.relative_to(ROOT)}: Markdown file is not UTF-8")
        continue
    for target in link_pattern.findall(content):
        target = target.strip().split()[0].strip("<>")
        if not target or target.startswith(("https://", "http://", "mailto:", "#")):
            continue
        path_part = target.split("#", 1)[0]
        if path_part:
            resolved = (md.parent / path_part).resolve()
            if not resolved.exists():
                errors.append(f"{md.relative_to(ROOT)}: broken local link: {target}")

# Controlled document metadata and unique canonical IDs.
document_ids = {}
for rel in CONTROLLED_METADATA:
    path = ROOT / rel
    if not path.is_file():
        continue
    header = "\n".join(path.read_text(encoding="utf-8").splitlines()[:20])
    values = {}
    for field in REQUIRED_METADATA:
        match = re.search(rf"\*\*{re.escape(field)}:\*\*\s*(.+)", header)
        if not match:
            errors.append(f"{rel}: missing controlled metadata field '{field}'")
        else:
            values[field] = match.group(1).strip()
    doc_id = values.get("Document ID")
    if doc_id:
        if doc_id in document_ids:
            errors.append(f"Duplicate controlled Document ID {doc_id}: {document_ids[doc_id]} and {rel}")
        document_ids[doc_id] = rel
    version = values.get("Version", "")
    if version and not re.match(r"^\d+\.\d+\.\d+(?:-[0-9A-Za-z.-]+)?$", version):
        errors.append(f"{rel}: Version must be SemVer or SemVer prerelease, got '{version}'")

# Requirement definition IDs must be unique at their source of truth.
requirement_pattern = re.compile(r"^\s*-\s*\*\*(REQ-[A-Z]+-\d{3})(?:\s+[^*]+)?\*\*:?")
requirement_definitions = {}
for rel in ("docs/requirements/SRS.md", "docs/requirements/ENGINE-REQUIREMENTS.md"):
    path = ROOT / rel
    if not path.is_file():
        continue
    for line_no, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        match = requirement_pattern.match(line)
        if match:
            req_id = match.group(1)
            if req_id in requirement_definitions:
                errors.append(f"Duplicate requirement definition {req_id}: {requirement_definitions[req_id]} and {rel}:{line_no}")
            requirement_definitions[req_id] = f"{rel}:{line_no}"

# Canonical event type and contract ID uniqueness/version checks.
event_doc = ROOT / "docs/interfaces/EVENT-CONTRACTS.md"
event_ids, event_types = {}, {}
event_row = re.compile(r"^\|\s*(AIR-EVT-[A-Z]+-\d{3})\s*\|\s*\x60([^\x60]+)\x60\s*\|\s*\x60([^\x60]+)\x60\s*\|")
if event_doc.is_file():
    for line_no, line in enumerate(event_doc.read_text(encoding="utf-8").splitlines(), 1):
        match = event_row.match(line)
        if not match:
            continue
        contract_id, event_type, version = match.groups()
        if contract_id in event_ids:
            errors.append(f"Duplicate event contract ID {contract_id}: {event_ids[contract_id]} and EVENT-CONTRACTS.md:{line_no}")
        if event_type in event_types:
            errors.append(f"Duplicate canonical event type {event_type}: {event_types[event_type]} and EVENT-CONTRACTS.md:{line_no}")
        if not re.match(r"^[a-z][a-z0-9_]*(?:\.[a-z][a-z0-9_]*)+$", event_type):
            errors.append(f"EVENT-CONTRACTS.md:{line_no}: invalid canonical event type '{event_type}'")
        if not re.match(r"^\d+\.\d+\.\d+(?:-[0-9A-Za-z.-]+)?$", version):
            errors.append(f"EVENT-CONTRACTS.md:{line_no}: invalid event schema version '{version}'")
        event_ids[contract_id] = f"EVENT-CONTRACTS.md:{line_no}"
        event_types[event_type] = f"EVENT-CONTRACTS.md:{line_no}"

for required_event in ("order.state.changed", "execution_attempt.state.changed"):
    if required_event not in event_types:
        errors.append(f"Canonical event missing from event registry: {required_event}")

# Canonical service ID and public route uniqueness.
service_doc = ROOT / "docs/backend/SERVICE-AND-MODULE-SPECIFICATIONS.md"
service_names = {}
if service_doc.is_file():
    in_catalogue = False
    for line_no, line in enumerate(service_doc.read_text(encoding="utf-8").splitlines(), 1):
        if line.startswith("## 2. Canonical service catalogue"):
            in_catalogue = True
            continue
        if in_catalogue and line.startswith("## "):
            break
        if in_catalogue and line.startswith("|") and not line.startswith("| Service ID") and not line.startswith("|---"):
            cols = [part.strip().strip(chr(96)) for part in line.strip("|").split("|")]
            if len(cols) >= 2:
                service_id, display_name = cols[0], cols[1]
                if not re.match(r"^[a-z][a-z0-9]*(?:-[a-z0-9]+)*$", service_id):
                    errors.append(f"SERVICE-AND-MODULE-SPECIFICATIONS.md:{line_no}: service ID must be lowercase kebab-case: {service_id}")
                if service_id and service_id in service_names:
                    errors.append(f"Duplicate service ID '{service_id}': {service_names[service_id]} and SERVICE-AND-MODULE-SPECIFICATIONS.md:{line_no}")
                elif service_id:
                    service_names[service_id] = f"SERVICE-AND-MODULE-SPECIFICATIONS.md:{line_no}"

api_doc = ROOT / "docs/interfaces/API-CONTRACTS.md"
routes = {}
route_pattern = re.compile(r"^\|\s*(GET|POST|PUT|PATCH|DELETE)\s*\|\s*(/[^|]+)\|")
if api_doc.is_file():
    for line_no, line in enumerate(api_doc.read_text(encoding="utf-8").splitlines(), 1):
        match = route_pattern.match(line)
        if match:
            method, route = match.groups()
            route = route.strip()
            key = (method, route)
            if not route.startswith("/api/v1/"):
                errors.append(f"API-CONTRACTS.md:{line_no}: public route must start /api/v1/: {route}")
            if key in routes:
                errors.append(f"Duplicate public API route {method} {route}: {routes[key]} and API-CONTRACTS.md:{line_no}")
            routes[key] = f"API-CONTRACTS.md:{line_no}"

# Cross-document state-machine and persistence references.
state_doc = ROOT / "docs/trading/ORDER-LIFECYCLE-STATE-MACHINES.md"
if not state_doc.is_file():
    errors.append("Missing canonical OMS/EMS state-machine specification")
else:
    state_text = state_doc.read_text(encoding="utf-8")
    for token in ("SUBMISSION_UNKNOWN", "RECONCILED_ABSENT", "REQUIRES_REAUTHORIZATION", "order.state.changed", "execution_attempt.state.changed"):
        if token not in state_text:
            errors.append(f"Canonical OMS/EMS state-machine document missing required token: {token}")
for rel in (
    "docs/interfaces/API-CONTRACTS.md",
    "docs/trading/EXECUTION.md",
    "docs/quant/ORDER-MANAGEMENT-SPECIFICATION.md",
    "docs/broker/CAPITAL-COM-EXECUTION-AND-POSITION-SYNC-SPEC.md",
    "docs/frontend/STATE-MANAGEMENT-AND-UI-BACKEND-CONTRACTS.md",
    "docs/quant/EXECUTION-MANAGEMENT-SPECIFICATION.md",
    "docs/quality/BROKER-TESTING-DEPLOYMENT-SPEC.md", "docs/quality/VALIDATION-STRATEGY.md",
):
    path = ROOT / rel
    if path.is_file() and "ORDER-LIFECYCLE-STATE-MACHINES.md" not in path.read_text(encoding="utf-8"):
        errors.append(f"{rel}: must reference canonical ORDER-LIFECYCLE-STATE-MACHINES.md")

schema_doc = ROOT / "docs/data/SCHEMA-SPECIFICATION.md"
if schema_doc.is_file():
    schema_text = schema_doc.read_text(encoding="utf-8")
    tick = chr(96)
    for entity in ("orders", "order_transition", "execution_attempt", "execution_attempt_transition", "broker_execution_fact"):
        if f"{tick}{entity}{tick}" not in schema_text and f"| {entity} |" not in schema_text:
            errors.append(f"SCHEMA-SPECIFICATION.md missing canonical entity: {entity}")
backend_db = ROOT / "docs/backend/DATABASE-AND-DATA-MODEL-SPECIFICATION.md"
if backend_db.is_file():
    db_text = backend_db.read_text(encoding="utf-8")
    if "Derivative database implementation guide" not in db_text or "non-deployable" not in db_text:
        errors.append("Backend database specification must remain explicitly derivative/non-deployable")
    if "schema_version text NOT NULL" not in db_text:
        errors.append("Backend outbox DDL must use string SemVer schema_version")

# Migration ordering becomes enforceable when the canonical migration root exists.
migration_root = ROOT / "database/migrations/postgresql"
if migration_root.exists():
    migrations = sorted(p.name for p in migration_root.glob("*.sql"))
    if not migrations:
        notices.append("PostgreSQL migration root exists but contains no SQL migrations")
    numbers = []
    for name in migrations:
        match = re.match(r"^(\d{6})_[a-z0-9_]+\.sql$", name)
        if not match:
            errors.append(f"Invalid migration filename (expected 000001_description.sql): {name}")
        else:
            numbers.append(int(match.group(1)))
    if len(numbers) != len(set(numbers)):
        errors.append("Duplicate PostgreSQL migration sequence number")
    if numbers != sorted(numbers):
        errors.append("PostgreSQL migrations are not in ascending sequence order")
else:
    notices.append("Migration ordering check pending: canonical database/migrations/postgresql/ root is not yet implemented")

# Payload-level compatibility requires machine-readable schema baselines.
if not (ROOT / "contracts/openapi/openapi.yaml").is_file():
    notices.append("API payload-level compatibility pending: approved OpenAPI baseline is not present; route-level compatibility is checked by check_contract_compatibility.py")
if not (ROOT / "contracts/events").is_dir():
    notices.append("Event payload compatibility check pending: machine-readable event schemas are not present")

if errors:
    print("\n".join(errors))
    if notices:
        print("\nGovernance checks pending:\n- " + "\n- ".join(notices))
    sys.exit(1)

print(
    "Documentation governance passed: "
    f"{len(set(REQUIRED))} required artifacts, {len(requirement_definitions)} requirement definitions, "
    f"{len(event_types)} canonical event types, {len(service_names)} service names, {len(routes)} public routes."
)
for notice in notices:
    print(f"PENDING: {notice}")
