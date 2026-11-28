# MITRE ATT&CK for ICS – Evidence Mapping

## 1. Purpose and scope

This document maps selected MITRE ATT&CK for ICS techniques to the
synthetic observable evidence, engineered features, and deterministic
rules present in the URAI ransomware-resilience proof of concept.

This is a threat-context and evidence-coverage mapping. It is not a
claim of complete ATT&CK coverage, validated technique detection,
production effectiveness, or operational technology security
certification.

All evidence described here is synthetic. No live PLC, SCADA, DCS,
controller, or industrial network telemetry was used to validate
these mappings.

## 2. Technique mapping

### T0886 – Remote Services

**Coverage assessment: Supporting evidence implemented; technique-level
detection not independently validated.**

Relevant observable evidence includes:
- `remote_connections`
- `remote_sessions`
- `remote_session_fan_out`
- `remote_sessions`
- `zone_crossings`
- `zone_transitions`
- `zone_path`
- `protected_zone_adjacency`

Relevant engineered features in
`config/ransomware/features/window_features.py` include:
- `remote_admin_peer_count`
- `new_peer_count`
- `zone_crossing_count`
- `substation_support_exposure_count`
- `dcs_support_exposure_count`

Relevant deterministic rule:
- `RW-070-R02` – cross-zone movement. It evaluates zone-crossing
  evidence together with remote-admin peer or new-peer evidence.

**Limitation:** These features provide indicators of remote access and
network movement in synthetic event windows. They do not establish
malicious intent, identify a specific ATT&CK procedure, or validate
detection against real remote-service activity.

### T0849 – Masquerading

**Coverage assessment: Indirect supporting evidence; no dedicated
technique-specific detection established.**

Relevant observable evidence includes:
- `account_novelty`
- `authentication_novelty`
- `new_source_host`
- `host_novelty`
- `signer_metadata`
- `signer_hash_metadata`
- `privilege_changes`
- `privilege_transition`
- `suspicious_account_activity`

Relevant engineered features include:
- `new_source_relationship_count`
- `distinct_source_host_count`
- `privilege_change_count`
- `auth_failure_count`

Relevant deterministic rules:
- `RW-070-R01` – unusual privileged access.
- `RW-070-R06` – maintenance authorization contradiction.

**Limitation:** Novel accounts, hosts, signers, or privilege changes
may support an investigation, but do not prove impersonation,
identity spoofing, or masquerading. No dedicated T0849 detector or
technique-specific validation is claimed.

### T0831 – Manipulation of Control

**Coverage assessment: OT context represented; direct manipulation
evidence not established.**

Relevant project context includes:
- Energy SCADA support and substation assets.
- Petrochemical DCS support and SIS/ESD adjacency evidence.
- PLC and protected-node references in the synthetic asset and
  protected-node configurations.
- Engineering access, configuration activity, project-file
  integrity, service changes, and protected-zone adjacency evidence.

Relevant engineered sector features include:
- `scada_visibility_ratio`
- `substation_support_exposure_count`
- `relay_management_adjacency_count`
- `dcs_support_exposure_count`
- `sis_esd_adjacency_count`

Relevant deterministic rules may identify supporting conditions:
- `RW-070-R02` – cross-zone movement.
- `RW-070-R04` – protected-boundary adjacency.
- `RW-070-R06` – maintenance authorization contradiction.

**Limitation:** The inspected feature and rule evidence does not
establish direct controller-command manipulation telemetry or
validated detection of malicious control actions. Asset context,
engineering access, and configuration activity are not equivalent
to observing manipulation of a control process.

### T0869 – Standard Application Layer Protocol

**Coverage assessment: Gap; no protocol-specific detection evidence
established.**

The inspected feature taxonomy and window calculations contain
network, remote-session, zone-crossing, communications-health, and
communications-evidence indicators.

However, no protocol-specific feature, protocol parser, or
T0869-specific deterministic rule has been established by this
mapping review.

**Limitation:** General network or communications evidence must not
be represented as detection of a particular standard application
layer protocol or malicious use of that protocol.

## 3. Evidence-to-rule traceability

| Evidence area | Engineered feature or rule | Mapping relevance |
|---|---|---|
| Remote access | `remote_admin_peer_count`, `new_peer_count` | T0886 supporting evidence |
| Network movement | `zone_crossing_count`, `RW-070-R02` | T0886 supporting evidence |
| Identity novelty | `new_source_relationship_count`, `RW-070-R01` | T0849 indirect evidence |
| Privilege changes | `privilege_change_count`, `RW-070-R01`, `RW-070-R06` | T0849 indirect evidence |
| OT asset context | SCADA, DCS, PLC and protected-node references | T0831 context |
| Engineering/configuration activity | Sector-specific exposure and adjacency features | T0831 context |
| Protocol-specific inspection | No established protocol feature or rule | T0869 gap |

## 4. Safety boundaries

This mapping does not authorize or perform:
- Controller queries or writes.
- SCADA, DCS, or PLC commands.
- Network isolation or account disabling.
- Service restarts or process-control changes.
- Project downloads, logic changes, or physical process actions.

The proof of concept retains its synthetic-only and human-review
safety boundaries. It does not claim to determine physical safety
or operational state.

## 5. Validation status and limitations

- The mapping is based on source-level inspection of the current
  feature taxonomy, window feature calculations, deterministic
  rules, and synthetic sector context.
- The presence of an observable or feature does not prove a
  technique-specific detection.
- No real industrial environment or live OT telemetry was used.
- No ATT&CK technique-level precision, recall, or coverage score
  is claimed.
- T0831 and T0869 require additional evidence before stronger
  coverage claims can be made.
- T0849 remains indirect without a dedicated technique-specific
  detector and validation.
- T0886 has the strongest supporting evidence in the current
  implementation, but still requires technique-specific evaluation.

## 6. Reference

MITRE ATT&CK for ICS:
https://attack.mitre.org/matrices/ics/

Technique references:
- T0886 – Remote Services:
  https://attack.mitre.org/techniques/T0886/
- T0849 – Masquerading:
  https://attack.mitre.org/techniques/T0849/
- T0831 – Manipulation of Control:
  https://attack.mitre.org/techniques/T0831/
- T0869 – Standard Application Layer Protocol:
  https://attack.mitre.org/techniques/T0869/
