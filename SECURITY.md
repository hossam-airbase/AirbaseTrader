# Security Policy

## Reporting a vulnerability

Do not publish exploit details, credentials, account data, session tokens or exploitable broker workflows in public issues or discussions.

1. Prefer GitHub **Report a vulnerability** in the repository Security tab when private vulnerability reporting is enabled. Submit a private advisory with the affected commit, impact, sanitized reproduction, and mitigation.
2. If that control is unavailable, open a minimal public issue titled **Private security contact requested**. Include no vulnerability details, proof of concept, account information or suspected exploit path. Ask maintainers to provide a private disclosure channel; move technical details only after that channel is established.
3. If the repository issue tracker is unavailable, use the public contact method listed on the repository owner's GitHub profile. Do not guess or construct an email address.

Use synthetic accounts and sanitized logs. Never include live API keys, session tokens, account identifiers or real statements. Do not test accounts or infrastructure without explicit authorization.

## Security-sensitive areas

Broker credentials, environment isolation, order submission, risk authorization, strategy sandboxing, AI tool permissions, audit integrity, dependency supply chain and deployment credentials.

## Core invariants

Least privilege; no direct strategy/AI broker credentials; fail-closed exposure increase when risk/account state is uncertain; no blind retry on ambiguous submission; secret scanning and dependency review before production.
