# Responsible AI — Accountability (Cycle 2)

## Scope
The Cycle 2 internal inference API records structured application audit events in
`apps/ml-services/config/ransomware/rw1006_internal_api_cycle2.py`.

## Audit events
The API emits JSON-formatted events for:
- `succeeded` — inference completed successfully.
- `rejected` — request rejected with a client-side HTTP status.
- `failed` — server-side error or unexpected exception.

Records include a UTC timestamp, request ID, trace ID, endpoint, outcome,
status code, scenario ID, industry, and site type. Successful records also
include the bundle version, decision, and relevant safety-contract flags.

## Privacy safeguards
Audit records do not include the raw observable input payload or site ID.
Unexpected exception details are not copied into the audit event.

## Verification
Targeted tests in
`apps/ml-services/tests/ransomware/test_rw1006_internal_api_cycle2.py`
verify successful and rejected request audit events and check that raw input
and site ID are not logged.

## Limitations
These are application logs, not an immutable or tamper-evident audit store.
Durable retention, access controls, and centralized log management depend on
deployment configuration. The current event does not identify an authenticated
human operator. This implementation supports request traceability; it does
not establish regulatory audit compliance.

## Safety boundary
The ransomware resilience prototype remains synthetic-only. Human approval
is required, no real action is executed, and operational or physical safety
status is not determined by this inference API.
