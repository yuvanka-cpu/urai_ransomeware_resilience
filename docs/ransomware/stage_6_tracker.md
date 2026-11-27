# Stage 6 — Feature Engineering and Validation Tracker

**Status:** In Progress / Review

## Scope
- Canonical feature schema and feature ordering.
- Offline/online feature parity.
- Feature leakage protection.
- Feature availability and canonical unit validation.
- Cycle 3 observable-evidence feature contracts.
- Non-finite feature-value detection during parity comparison.

## Verification evidence
- Focused Stage 6 test batch: **132 passed**.
- Offline/online parity checks cover synthetic canonical events, out-of-order replay, and duplicate events.
- Parity comparison rejects non-finite values, including NaN and infinity.
- Leakage guard rejects forbidden fields and accepts permitted observable features.
- Cycle 2 inference contract checks the expected 56 model inputs: 54 numerical features and 2 categorical fields.
- Canonical feature-unit and Cycle 3 feature availability contracts are covered by focused tests.
- Offline Parquet verification is a one-row schema smoke test, not broad dataset parity validation.

## Limitations and open evidence
- Evidence is synthetic; real-world feature validity and operational performance are not established.
- Temporal scoring and feature-level attribution remain unavailable where evidence is missing.
- SHAP explanations are not established as available.
- Canonical event metric registry remains empty pending approved metric definitions and units.
- This verification does not establish production readiness or successful ransomware detection.

## Acceptance notes
Retain the In Progress / Review status until outstanding evidence and owner decisions are resolved. Do not use the protected final holdout for inspection, testing, tuning, or threshold changes.
