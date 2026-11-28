# AI Model Benchmarking and Evaluation Report

## 1. Purpose and scope

This report consolidates existing synthetic ransomware-resilience
model evaluation, calibration, threshold-selection, artifact-loading,
inference, and API-latency evidence.

It documents measured results and known limitations. It does not
claim production readiness, reliable ransomware detection, or
operational technology deployment suitability.

All experiments described here use synthetic project scenarios.
The untouched final holdout was not evaluated or loaded in the
referenced benchmark reports.

## 2. Evaluation population and feature contract

The RW-070-6 CatBoost evaluation scorecard reports:

- Evaluated split: `test`
- Test scenarios: 14
- Attack scenarios: 6
- Benign scenarios: 4
- Fault scenarios: 2
- Rows: 42
- Windows: 1, 5, and 15 minutes
- Rows per scenario: 3
- Observable features: 54
- Model input features: 56
- Baseline threshold: 0.5
- Untouched holdout: `sealed_not_evaluated`

Each scenario contributes three time-window rows. These rows are
not independent scenarios and must not be presented as 42
independent attack or benign cases.

The evaluation scorecard states that truth labels are used for
evaluation and slicing, not as model inputs. It also states that
features are limited to observable events at or before the relevant
evaluation anchor.

## 3. CatBoost test performance

The RW-070-6 scorecard reports the following row-level results
at threshold 0.5:

| Metric | Result |
|---|---:|
| Accuracy | 28.57% |
| Balanced accuracy | 29.17% |
| Precision | 25.00% |
| Recall | 33.33% |
| F1 score | 28.57% |
| False-positive rate | 75.00% |
| ROC-AUC | 0.1944 |
| PR-AUC | 0.3345 |
| Positive rows | 18 |
| Negative rows | 24 |
| Total rows | 42 |

**Interpretation:** These results show weak discrimination and
an unacceptable false-positive rate for operational use. The
model must not be described as a validated ransomware detector.

The scorecard's benign-family false-positive rate is based on
windows ending on or containing each benign-family event; it is
not an isolated-operation false-positive rate.

## 4. Logistic stacking

The RW-090-2 report records:

- 36 synthetic development scenarios.
- 108 rows.
- 84 negative and 24 positive labels.
- 10 stacking features.
- Five component layers.
- Regularized logistic stacking.
- Training-fit accuracy: 77.78%.
- OOF-only training scope.
- No calibration split or final holdout used for fitting.
- Temporal component unavailable in all 108 rows.

The report preserves missing-component indicators and named
evidence layers. It does not directly average component scores.

**Interpretation:** The 77.78% figure is training-fit accuracy,
not independent test accuracy. The unavailable temporal component
is explicitly represented rather than fabricated or silently
substituted. This result must not be presented as proof of
generalization.

## 5. Probability calibration

The RW-090-3 report uses 30 calibration rows from 10 synthetic
calibration scenarios, with 15 rows per sector.

| Metric | Before calibration | After calibration |
|---|---:|---:|
| Brier score | 0.2653 | 0.2340 |
| 5-bin ECE | 0.1847 | 0.1315 |
| Log loss | 0.7357 | 0.6606 |

Calibration improved all three reported aggregate metrics.

The report records calibration-split-only use and confirms that
the test split and final holdout were not used for calibration.
It also preserves raw component scores and explicitly handles
insufficient sector data.

**Limitation:** Calibration improvement does not establish good
attack discrimination or operational detection performance.
The calibration sample is small and synthetic.

## 6. Threshold policy and sensitivity

The RW-090-4 threshold policy uses observed development scenario
scores, with maximum calibrated probability as the scenario
aggregation method.

Selected thresholds:

- Investigate: `0.410065`
- High risk: `0.439306`

The selected development result reports:

- 8 attack scenarios and 28 benign scenarios.
- 6 of 8 attacks at investigate-or-higher (75% recall).
- 1 of 8 attacks at high risk (12.5% recall).
- 13 of 28 benign scenarios at investigate-or-higher.
- False-positive rate: 46.43%.

Threshold sensitivity is substantial:

- At a threshold shift of -0.05, false-positive rate rises to
  100%.
- At a threshold shift of +0.05, investigate-or-higher attack
  recall falls to 0%.

Threshold selection used train and validation development
scenarios. The report states that test, calibration, and final
holdout splits were not used for threshold selection and that
thresholds were frozen before final holdout evaluation.

**Interpretation:** The selected operating point trades substantial
false alerts for partial attack recall. The sensitivity results
show that this policy is fragile and requires further independent
evaluation. It is not an operationally validated threshold.

## 7. CatBoost runtime benchmark

The RW-070-7 benchmark measures the CatBoost artifact only, not
the later end-to-end API.

Environment recorded by the report:

- Python 3.12.10
- CatBoost 1.2.10
- Windows 64-bit
- Batch size: 42
- 10 warm-up runs
- 50 timed inference runs

### Artifact loading

| Measurement | Runs | p50 | p95 | Maximum |
|---|---:|---:|---:|---:|
| Cold load | 5 | 2.14 ms | 3.12 ms | 3.28 ms |
| Warm load | 10 | 1.90 ms | 3.56 ms | 4.53 ms |

### Warm batch inference

| Measurement | Result |
|---|---:|
| Batch size | 42 |
| Timed runs | 50 |
| p50 | 2.89 ms |
| p95 | 6.95 ms |
| Maximum | 12.35 ms |
| Peak working set | approximately 158.18 MB |

The benchmark reports that the untouched holdout was neither
loaded nor evaluated.

**Limitation:** These figures describe one CatBoost artifact and
a local benchmark environment. They do not measure full-system
throughput, concurrent users, deployment network conditions,
long-duration stability, or production resource consumption.

## 8. End-to-end API latency

The RW-100-7 report measures the warm
`/internal/ransomware/infer` endpoint:

- Warm-up runs: 10
- Timed runs: 50
- p50: 40.95 ms
- p95: 47.32 ms
- Maximum: 84.53 ms
- Requirement: warm p95 below one second
- Recorded result: passed

This is an endpoint latency result for the tested environment.
It does not establish production-scale throughput, availability,
or resilience under load.

## 9. Artifact provenance caveat

The RW-070-6 evaluation scorecard records model SHA-256:

`5ab4efa512e4099a7d4afc717d797ff6310976b9719a50d2b3e8860a2c3c7bd8`

The RW-070-7 runtime benchmark records model SHA-256:

`ad66f679dfa88f8adc2b8da2536d0563be706a08c5f4e31ef189e6b488d6cb05`

Both reports reference the CatBoost model path, but the recorded
hashes differ. Their exact artifact-version relationship must be
reconciled before the evaluation and runtime measurements are
treated as measurements of an identical binary artifact.

The reports are therefore retained as separate evidence records.

## 10. Holdout and evaluation integrity

The reported artifacts explicitly state that the untouched final
holdout was not used for:
- CatBoost evaluation in RW-070-6.
- CatBoost runtime benchmark population in RW-070-7.
- Logistic stacking fitting in RW-090-2.
- Calibration in RW-090-3.
- Threshold selection in RW-090-4.

The frozen holdout directory must remain untouched. No additional
inspection, rerun, tuning, or threshold selection against that
holdout is authorized by this report.

## 11. Overall assessment

| Area | Assessment |
|---|---|
| CatBoost test discrimination | Weak |
| False-positive performance | Poor |
| Logistic stacking | Implemented; independent generalization not established by training-fit accuracy |
| Probability calibration | Aggregate metrics improved on a small synthetic calibration sample |
| Threshold robustness | Sensitive to small threshold changes |
| CatBoost artifact latency | Fast in the measured local benchmark |
| End-to-end warm API latency | Below the measured one-second target |
| Holdout discipline | Reports record holdout exclusion |
| Artifact reproducibility | Hash discrepancy requires reconciliation |
| Production readiness | Not established |

## 12. Further benchmarking required

Before any operational or production claim, the project requires:

1. Reconcile model hashes and artifact provenance across reports.
2. Conduct a new, independently governed evaluation cycle using
   newly generated and approved scenarios, not the frozen holdout.
3. Increase the number and diversity of attack, benign, fault,
   sector, site, and asset scenarios.
4. Report confidence intervals and scenario-level as well as
   row-level metrics.
5. Evaluate precision, recall, false-positive rate, PR-AUC,
   calibration, and alert burden separately by sector.
6. Benchmark end-to-end throughput, concurrency, sustained load,
   memory, failure recovery, and cold-start behavior.
7. Evaluate technique-specific ATT&CK mappings only with
   dedicated evidence and labelled test scenarios.
8. Keep human approval and synthetic-only safety boundaries in
   force during the proof-of-concept phase.

## 13. Final statement

The current prototype demonstrates an implemented ML pipeline,
stacking and calibration artifacts, threshold-policy analysis,
and measured local runtime performance.

The current detection metrics remain weak, threshold sensitivity
is high, and artifact provenance needs reconciliation. These
results support continued controlled research and development,
not production deployment or claims of reliable ransomware
detection.
