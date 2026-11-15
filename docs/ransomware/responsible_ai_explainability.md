# Responsible AI: Explainability

## Current implementation

Cycle 2 canonical inference exposes a `component_score_transparency` explanation alongside its decision.

The explanation reports:
- The final decision.
- Rule, anomaly, CatBoost, and graph component scores.
- The calibrated probability.
- The configured investigate and high-risk thresholds.
- Components that are unavailable for the inference.

## Known limitations

- The temporal component is currently unavailable and is reported as `null`.
- This is component-level transparency, not feature-level attribution.
- Full-ensemble SHAP explanations are not currently available.
- The reported scores provide visibility into inference inputs; they do not establish causal reasons for a decision.
- Offline SHAP support for the CatBoost component must not be represented as a full-ensemble explanation.

## Responsible-use boundary

These explanations support human review of the synthetic defensive prototype. They do not replace human approval, establish operational safety, or authorize automated response actions.
