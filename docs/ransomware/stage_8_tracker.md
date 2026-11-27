# Stage 8 — Challenger Evaluation and Model Selection Tracker

**Status:** Completed / Challenger Rejected

## Scope
- Challenger model evaluation and comparison.
- Model promotion and rejection decisions.
- Retention of the approved baseline.
- Documentation of model-selection limitations.

## Recorded decision
- No challenger model was promoted.
- The deterministic weighted graph baseline was retained.
- The existing model pipeline remains:
  `rw0704_catboost → rw0902_logistic_stacking → rw0903_sector_calibration → rw0904_threshold_policy`.
- The challenger rejection decision does not establish successful ransomware detection.

## Limitations
- Stage 7 detection acceptance remains failed.
- Synthetic evaluation does not establish real-world or operational technology performance.
- No production deployment or autonomous response is approved.
- No model or threshold tuning may use the protected final holdout.

## Acceptance boundary
Retain the challenger rejection decision unless a new evaluation cycle is approved with independent data, documented provenance, reproducible evaluation, and explicit owner approval.

**Current conclusion:** Existing challenger was not accepted for promotion; the deterministic weighted graph baseline remains retained.
