# OIL_CRUDE DEMO Historical Extraction Runbook

**Document ID:** ATP-OIL-EXTRACT-001 | **Version:** 0.1.0-proposed  
**Workflow:** `.github/workflows/oil-crude-demo-extract.yml`  
**Worker:** `scripts/extract_capital_oil_crude.py`  
**GitHub environment:** `capital-demo-acceptance`

## 1. Security model

Capital.com currently documents only API keys with trading privileges; it does not offer a read-only API-key class. The worker therefore enforces read-only behavior locally:
- hard-coded DEMO API hostname;
- hard-coded epic `OIL_CRUDE`;
- HTTP method/path allowlist: `POST /api/v1/session` solely for authentication, `GET /api/v1/accounts`, `GET /api/v1/session`, and `GET /api/v1/prices/OIL_CRUDE`;
- every other method/path is rejected before network I/O;
- no broker order, position, account-preference, account-switch, key-management or account-lifecycle function exists;
- no account switching: the worker checks the current account and aborts on mismatch;
- no secrets or session headers are printed or written to artifacts.

The API credential itself remains capable of trading at the broker. This is application-enforced read-only, not a broker-issued read-only credential. Use a dedicated DEMO API key if possible, and keep LIVE credentials out of this GitHub environment.

## 2. Required GitHub Environment secrets

Configure in repository Settings → Environments → `capital-demo-acceptance`:

| Secret | Purpose |
|---|---|
| `CAP_API_KEY` | Capital.com API key |
| `CAP_IDENTIFIER` | Capital.com login identifier |
| `CAP_API_PASSWORD` or `CAP_PASSWORD` | API key custom password |

The workflow sets `CAP_ENV=demo` and hardcodes the official DEMO hostname. It does not read or depend on `CAP_ALLOW_TRADING`; no trading path is present in the worker.

Before the first run, verify that the three secrets already configured in this environment use the names above. Do not paste their values into issues, PR comments, workflow inputs or ChatGPT.

## 3. Run the workflow

GitHub requires a `workflow_dispatch` workflow file to exist on the repository's default branch before the Actions UI exposes the Run workflow control. This PR is still Draft, so the workflow cannot yet be dispatched from the branch. After the existing documentation audit and authorized merge, open Actions → **OIL_CRUDE DEMO Historical Extraction** → Run workflow.

Inputs:
- `account_id`: exact account ID selected by the operator. The worker enumerates all DEMO accounts and verifies that this ID is the current active API session account. It never calls `PUT /session`.
- `from_utc`: use `auto` to probe backwards for the broker's available history, or provide an explicit UTC ISO timestamp.
- `to_utc`: UTC ISO timestamp.
- `resolutions`: default all eight documented resolutions.

If the active account differs from the explicitly supplied account, the job fails closed. Select the intended DEMO account through Capital.com using the operator's normal process and rerun. The workflow does not change account context.

## 4. Automatic retention probing

With `from_utc=auto`, each resolution is scanned backwards in bounded blocks. Near-full responses are recursively split below the documented 1,000-bar cap. The scan stops after three consecutive empty blocks or a 15-year safety ceiling.

This establishes an empirical candidate retention boundary for that epic, resolution and account/session context. It is not proof that Capital.com has no older data: a market outage, instrument history gap, endpoint issue or broker retention policy can also produce empty windows. Review the manifest and independently validate the boundary before treating it as complete history.

## 5. Output and retention

The job uploads:
- `OIL_CRUDE_<RESOLUTION>.jsonl`: raw broker candle observations, preserving original response fields;
- `manifest.json`: environment, account fingerprint (SHA-256 only), requested range, resolution counts, file hashes, window counts and limitations.

Artifacts are retained for 30 days. Download and transfer approved research artifacts to the project's controlled data store before expiry. Do not commit raw account/trading data to this public repository.

After downloading the artifact, run `python3 scripts/analyze_oil_crude_history.py --input <artifact-directory> --output oil-crude-analysis`. This offline tool validates bid/ask OHLC pairs, derives midpoint OHLC for descriptive indicators, computes ATR14/EMA9/EMA21, spread percentiles, UTC-hour spread buckets, timestamp conflicts and data gaps. It does not fit a futures interpolation model or optimize strategies; it is a first-pass descriptive analysis only.

Historical API response records include `snapshotTime`, `snapshotTimeUTC`, and open/close/high/low bid and ask values in the currently published example, plus `lastTradedVolume`. Preserve these fields as broker evidence; validate their exact semantics and actual OIL_CRUDE response behavior before deriving a canonical bar. Source: https://open-api.capital.com/

## 6. Current limitations / acceptance gates

- No live extraction has been executed by this documentation change; credentials are not accessible to the GitHub repository connector.
- The first workflow run is an authenticated contract test and empirical coverage probe.
- HTTP 429 currently fails the run safely; rerun after the broker's rate-limit window. No aggressive retry loop is used.
- The raw JSONL is not yet a normalized/chronologically sorted canonical dataset.
- The worker does not reconstruct historical tick bid/ask; it captures broker OHLC bid/ask fields at the API's candle resolution.
- Historical broker bars do not prove every intrabar executable quote or fill.
- Validate account response schemas, market identity, date-boundary inclusivity, resolution coverage and retention using the first artifact.

**Next research stage:** validate manifest and raw schema, normalize into immutable UTC bars, create a coverage/gap report, calculate bid/ask spread distributions and volatility/session features, then compare with independently licensed dated NYMEX WTI futures.
