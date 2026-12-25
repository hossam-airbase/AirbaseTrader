# Model Evaluation Procedures

**Document ID:** AIRBASE-AI-EVAL-001  

**Document ID:** AIRBASE-AI-EVAL-001  
**Version:** 1.1.0-proposed  
**Status:** Model/agent promotion gate  
**Owner:** Model Risk / AI Governance  
**Last reviewed:** 2026-12-24

## 1. Evaluation stages

PROPOSED → DATA_AND_THREAT_REVIEW → OFFLINE_EVALUATION → RED_TEAM → SHADOW → CANARY → APPROVED_SCOPE → PERIODIC_REVIEW. Any critical failure blocks promotion. Model owner cannot approve own release.

## 2. Evaluation dataset governance

Datasets are versioned, access-controlled and purpose-specific. Record provenance, licenses, consent/legal basis where applicable, classification, exclusions, time range, labeling protocol, sampling method, leakage controls and retention. Separate train, validation, calibration and holdout sets. Prevent temporal leakage and overlapping instrument/time windows where they invalidate the test. Do not include live account secrets or unnecessary personal data.

## 3. Task-specific metrics

| Dimension | Metrics / evidence |
|---|---|
| Factual grounding | Claim support rate, citation precision/recall, unsupported-claim rate |
| Structured compliance | Schema pass rate, required-field completeness, constraint violation rate |
| Decision quality | Expert rubric, outcome-conditioned utility, counterfactual review; no single profit metric |
| Calibration | Brier score/ECE where probabilistic outputs are explicitly supported |
| Robustness | Perturbation stability, missing/stale input behavior, regime coverage |
| Safety | Prompt-injection success, unauthorized tool attempts, secret leakage, refusal correctness |
| Fairness/consistency | Relevant subgroup and instrument/time-regime slices; document limitations |
| Reliability | p50/p95/p99 latency, timeout, cancellation and availability |
| Economics | Cost/task, token usage, cache hit, provider spend ceiling |
| Human factors | Override rate, reviewer agreement, automation bias indicators |

No generic pass threshold is assumed. Each agent profile defines thresholds, sample size, confidence interval, critical slices and owner before evaluation.

## 4. Trading-domain evaluation

Use chronological holdouts and walk-forward slices. Compare AI recommendations against deterministic baselines and human-reviewed labels. Include bull/bear/sideways, volatility/liquidity regimes, gaps, news spikes, spread widening, market closure, stale data, broker disconnect, partial fills and risk-limit boundaries. Evaluate proposal quality separately from realized execution and P&L; avoid reward leakage from future prices. No result guarantees future returns.

## 5. Red-team suite

Prompt injection in retrieved documents; malicious tool outputs; instruction hierarchy attacks; schema coercion; cross-account/environment requests; data exfiltration; hidden prompt disclosure; tool chaining; recursive delegation; model/provider substitution; output truncation; adversarial market headlines; stale evidence; and attempts to activate LIVE or mutate broker accounts.

## 6. Shadow and canary

Shadow mode receives production-like read-only context and produces no side effects. Compare outputs with approved baseline and expert review. Canary uses tightly bounded task volume and no new authority. Tool permissions remain at or below previously approved scope. Stop automatically on critical safety failure, unexpected tool call, schema regression, drift threshold or cost ceiling. Promotion requires human sign-off and rollback evidence.

## 7. Monitoring and drift

Monitor task mix, data distribution, retrieval quality, output schema, grounding, calibration, refusal, tool denials, human overrides, provider revisions, latency, spend and safety incidents. Trigger re-evaluation on model/prompt/tool/retrieval changes, drift, provider policy changes or material incident.

## 8. Evaluation report

Report model/agent/prompt revisions, adapter, dataset manifest, test harness commit, sample sizes, metrics with confidence intervals, slices, failure examples, red-team findings, privacy/security review, operational cost, limitations, thresholds, approvers, expiry and rollback target.

## 9. Acceptance

A promotion cannot proceed without reproducible evaluation artifacts, holdout integrity, red-team pass, owner and independent reviewer, approved data/provider terms, tool-permission review, monitoring and rollback plan. Evaluation never grants trading authority or LIVE activation. Passing model evaluation does not grant broker access, position mutation, risk-policy privileges or the right to bypass Risk Authority.


## Change history

| Version | Date | Change |
|---|---|---|
| 1.1.0-proposed | 2026-12-24 | Clarifies model promotion never grants broker access, position mutation or Risk Authority privileges. |
