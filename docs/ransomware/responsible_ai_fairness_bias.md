# Responsible AI: Fairness & Bias (Cycle 2)

## Scope

This assessment compares ransomware detection performance across the
energy and petrochemical sectors using the existing Cycle 2 revalidation
scorecard.

The evaluation uses 14 scenarios from the pre-existing test partition.
It is not a newly generated untouched holdout. The original frozen
20-scenario holdout was not modified or rerun.

## Observed sector-level performance

| Metric | Energy | Petrochemical |
|---|---:|---:|
| Scenario count | 7 | 7 |
| Attack recall | 0.50 | 0.00 |
| Precision | 0.3333 | 0.00 |
| False-positive rate | 0.40 | 0.40 |
| Brier score | 0.2148 | 0.2232 |

## Findings

- Petrochemical attack recall is zero in this small evaluation sample.
- Energy attack recall is 0.50, which is also below an acceptable
  operational detection target.
- Both sectors have a false-positive rate of 0.40.
- The results indicate uneven sector-level performance and a need for
  further evaluation before relying on the model.
- The sample size is too small to establish a statistically reliable
  fairness conclusion or identify the cause of the performance gap.

## Bias and fairness limitations

- Sector is used here as an evaluation slice, not as a protected
  demographic attribute.
- No demographic fairness assessment is claimed.
- No causal conclusion about sector bias is established.
- Site-type and other subgroup-level performance have not been
  independently established by this assessment.
- These results must not be used to claim that the model is fair or
  unbiased.

## Mitigation and monitoring plan

- Preserve sector-level recall, precision, false-positive rate, and
  calibration metrics in future approved evaluations.
- Investigate missed petrochemical attack scenarios using permitted
  development and validation data only.
- Evaluate additional scenarios and report sample counts and uncertainty.
- Do not tune thresholds against the frozen holdout.
- Reassess sector-level performance after any approved model change.

## Responsible-use boundary

The current results do not meet the stated detection quality targets.
The prototype remains a synthetic defensive decision-support system.
Human approval is required, and these results do not authorize
automated response or operational deployment.
