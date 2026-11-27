# URAI Ransomware Resilience — Stage 5 Task Tracker

**Stage:** Stage 5 — Dataset Manifests, Split Integrity and Reproducibility
**Overall status:** In Progress

## Verified implementation

| Area | Status | Evidence |
|---|---|---|
| Dataset manifest metadata | RV | Generator version, seed, scenario family, industry, site, row counts, time range and truth references |
| File integrity | RV | Deterministic file hashes; changed file contents produce changed hashes |
| Split isolation | RV | Scenario IDs and seeds do not cross splits; unique scenario identities |
| Frozen assignment verification | RV | Tampered assignment rejected by deterministic scenario regeneration |
| Cycle 3 split construction | RV | 440 scenarios; 300 development and 140 calibration assignments |
| Asset-grouped isolation | RV | 22 assets; zero development/calibration asset overlap |
| Sector and variant coverage | RV | Both sectors and all four variants represented in both splits |
| Holdout separation | RV | Cycle 3 split builder creates development and calibration only; no new holdout |

## Verification record

27 November 2026: focused Stage 5 verification:
**23 passed, 0 failed** across manifest generation, split isolation, tamper rejection and Cycle 3 split assignment tests.

## Limitations and outstanding gates

1. Deterministic regeneration detects changed frozen assignments; it is not a cryptographic signature or trusted-authority attestation.
2. Test success does not establish clean-clone reproducibility or independent dataset certification.
3. Preserve existing split assignments and seeds. Do not tune against or inspect the protected final holdout.
4. Any future evaluation requires a separately authorised evaluation cycle.

## Completion decision

Stage 5 has verified implementation and focused test evidence. Keep the stage In Progress / Review until manifest provenance and reproducibility requirements are accepted by the project owner.

Never inspect, rerun, modify or tune against `evaluation/final_holdout/archive_stale_20261005/`.
