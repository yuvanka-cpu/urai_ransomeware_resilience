# Stage 7 — Detection and Evaluation Tracker

**Status:** In Progress / Acceptance Failed

## Scope
- Detection pipeline evaluation.
- Decision and risk-stage output validation.
- Attack detection precision and recall.
- Sector-level evaluation and evidence quality.
- Evaluation gate and limitations reporting.

## Existing evaluation evidence
- Detection pipeline: `rw0704_catboost → rw0902_logistic_stacking → rw0903_sector_calibration → rw0904_threshold_policy`.
- Existing final review recorded attack precision: **0** and attack recall: **0**.
- Detection acceptance gate: **FAILED**.
- Recorded disposition: `HOLD_FOR_NEW_EVALUATION_CYCLE`.
- No challenger model was promoted; deterministic weighted graph baseline remains retained.

## Limitations
- Do not describe the prototype as successfully detecting ransomware.
- Synthetic evaluation does not establish real-world or operational technology performance.
- No production deployment or autonomous containment is approved.
- Missing, stale, corrupt, or incompatible evidence must remain unavailable; do not silently substitute values.

## Protected evaluation boundary
- Do not inspect, list, read, rerun, modify, or tune against `evaluation/final_holdout/archive_stale_20261005/`.
- Do not change thresholds or model behavior using protected holdout information.
- Any future evaluation cycle must use newly approved data and documented split, provenance, and acceptance criteria.

## Exit criteria
- Approved evaluation dataset and provenance.
- Reproducible evaluation on permitted data.
- Documented precision, recall, false-positive rate, calibration, and sector-level results where supported.
- Explicit acceptance decision by the responsible project owner.

**Current conclusion:** Detection acceptance remains failed pending a new, independently approved evaluation cycle.
