# Secrets Management and Data Protection
**ID:** AIR-SEC-DATA-004 | **Version:** 1.0.0-proposed | **Status:** Proposed

## Data classification
| Class | Examples | Controls |
|---|---|---|
| C0 Public | public docs, public market metadata | integrity/provenance |
| C1 Internal | topology, non-sensitive metrics | authenticated access |
| C2 Confidential | strategies, account references, operator/personal data | encryption, least privilege, access audit |
| C3 Restricted | broker keys/tokens, signing keys, LIVE authorization, financial records | vault/KMS/HSM, strict workload scope, no plaintext export by default |

Classification follows data into derived features, logs, caches, backups, analytics and AI context.

## Secret lifecycle
Store secret bytes only in approved vault/KMS/HSM provider. Git stores references only. DEMO and LIVE use separate namespaces, identities, policies and encryption contexts. Broker credentials are readable only by Capital.com adapter; downstream services receive scoped evidence, not tokens. Use short-lived workload identity where supported. Static broker credential rotation is operator-controlled and exact broker semantics remain VERIFY_AGAINST_BROKER_SPEC.

Rotation sequence: authorize replacement; create new version; deploy adapter with versioned reference; verify session and selected account identity; retire old secret only after successful verification. Never rotate by changing broker account existence/configuration. Audit access metadata, not values. Redact API keys, CST/X-SECURITY-TOKEN, cookies, passwords, private keys and account identifiers at source and in central pipelines. Restrict/scrub crash dumps.

## Encryption and data lifecycle
Use TLS 1.2+ (prefer TLS 1.3), authenticated encryption at rest, envelope encryption and per-environment key hierarchy. Separate keys from data and backup administration. Rotation must preserve decryptability of retained evidence. Each dataset has owner, purpose, source, classification, lawful basis where applicable, residency, retention, access policy, deletion behavior and downstream-copy inventory.

Minimize collection. Do not copy full broker payloads into analytics/AI without necessity and authorization. Financial/order/audit evidence may have legal retention/immutability requirements; do not promise deletion before legal schedule review. Propagate eligible deletion to replicas, indexes, caches and analytics subject to legal hold.

## AI and telemetry
Never send credentials, private keys, session tokens or unnecessary personal/financial data to model providers. ACL is checked before retrieval. Retrieved text is untrusted. Telemetry uses allowlisted fields and pseudonymous IDs; no secrets or high-cardinality financial identifiers in metric labels. Exports/support bundles require authorization and redaction.

## Backup and verification
Backups encrypted, access-separated and immutable where supported; restore periodically. Define retention by dataset/legal owner; document media expiry/cryptographic erasure. Test secret canaries in logs/traces/dumps, cross-env vault denial, key rotation/restore, ACL-before-retrieval, telemetry privacy, export redaction and deletion propagation. Evidence records key IDs/versions, never key material.
