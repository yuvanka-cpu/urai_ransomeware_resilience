# Responsible AI — Safety & Privacy (Cycle 2)

## Scope
The Cycle 2 ransomware resilience prototype operates in synthetic-scenario
mode. It is a defensive decision-support prototype, not an operational
control system.

## Safety controls
- Synthetic scenarios only.
- Human approval is required.
- No real action is executed.
- Operational state is not claimed.
- Physical safety determination remains not_determined.
- Missing, corrupt, stale, incompatible, or slow artifacts are treated as
  unavailable rather than silently substituted.

## Input privacy and integrity
The internal API rejects unexpected top-level request fields and recursively
rejects reserved ground-truth fields inside observable_input.

In synthetic-scenario mode, observable_input is accepted for schema
compatibility but is not used to calculate inference results. Inference uses
the frozen synthetic event stream selected by scenario_id.

## Logging safeguards
Application audit events exclude raw observable_input and site_id.
Unexpected exception details are not copied into audit records.

## Verification
Cycle 2 API tests cover rejection of nested ground-truth fields and exclusion
of raw input and site identifiers from audit records. A dedicated inference-
invariance test confirms that changing observable_input does not change the
result for the same frozen synthetic scenario.

## Limitations
These controls do not establish production security or regulatory compliance.
Authentication, authorization, transport security, deployment hardening,
retention, and centralized log access controls require separate deployment
configuration and review.
