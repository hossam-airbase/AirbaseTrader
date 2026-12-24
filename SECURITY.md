# Security Policy

Do not disclose vulnerabilities, credentials, account data or exploitable broker workflows in public issues. Use GitHub private vulnerability reporting if enabled, or request a private maintainer channel.

Security-sensitive areas include broker credentials, environment isolation, order submission, risk authorization, strategy sandboxing, AI tool permissions, audit integrity, dependency supply chain and deployment credentials.

Never include live API keys, session tokens, account identifiers or real statements in reports. Use synthetic accounts and sanitized logs. Include affected commit, impact, reproduction and mitigation. Do not test accounts or infrastructure without authorization.

Core invariants: least privilege; no direct strategy/AI broker credentials; fail-closed exposure increase when risk/account state is uncertain; no blind retry on ambiguous submission; secret scanning and dependency review before production.
