# Standards and Governance Reference Mapping

## 1. Purpose and status

This document records how the URAI synthetic ransomware-resilience
proof of concept relates to selected industrial cybersecurity
standards and responsible AI references.

This is an informal engineering reference mapping, not a formal
compliance assessment, certification, audit, or claim of conformity.

URAI is a synthetic defensive research prototype. It is not
connected to live industrial control systems and does not execute
operational response actions.

## 2. ISA/IEC 62443 — Industrial Automation and Control Systems

The ISA/IEC 62443 series addresses cybersecurity requirements
and processes for industrial automation and control systems
(IACS), including lifecycle, asset-owner, system, and component
security considerations.

Official reference:
https://www.isa.org/standards-and-publications/isa-standards/isa-iec-62443-series-of-standards

| Reference | General subject | URAI relevance | Current evidence and gap |
|---|---|---|---|
| ISA/IEC 62443-2-1 | IACS asset-owner security program | Governance, ownership, security responsibilities | Human approval and safety boundaries are documented. No asset-owner security program is implemented or assessed. |
| ISA/IEC 62443-3-2 | Security risk assessment for system design | Threat context, asset/dependency modelling, risk analysis | Synthetic asset and dependency graphs provide research context. No formal 62443 risk assessment or zone/conduit security assessment is claimed. |
| ISA/IEC 62443-3-3 | System security requirements and security levels | System-level security requirements | API validation and safety controls exist in the prototype. No system security level has been assigned or verified. |
| ISA/IEC 62443-4-1 | Secure product development lifecycle | Secure engineering, verification, lifecycle practices | Selected tests, code review and engineering documentation exist. No certified secure development lifecycle assessment is claimed. |
| ISA/IEC 62443-4-2 | Technical security requirements for IACS components | Component security considerations | The prototype is not an IACS component and has not undergone 62443-4-2 assessment. |

### 2.1 Current engineering alignment

The following implementation choices are relevant design
considerations, but do not demonstrate standards conformity:

- Explicit synthetic-only operating mode.
- Human approval required for recommendation-oriented responses.
- No real operational action execution.
- Missing, stale, corrupt, incompatible, or slow evidence is
  represented as unavailable rather than silently substituted.
- Asset and dependency relationships are represented in a
  deterministic graph.
- Request validation and reserved ground-truth field rejection.
- Audit events exclude raw observable input and site identifiers.

### 2.2 Important limitations

The prototype does not implement or establish:

- Live IACS identity and access management.
- Industrial network segmentation or zone/conduit enforcement.
- Secure remote-access infrastructure.
- Control-system hardening or patch management.
- Industrial incident-response execution.
- Safety-system validation or functional safety certification.
- A formal 62443 security-level assessment.

No ISA/IEC 62443 certification or compliance is claimed.

## 3. NERC CIP — Critical Infrastructure Protection

NERC CIP reliability standards address cybersecurity and physical
security requirements for applicable Bulk Electric System (BES)
entities and systems.

Applicability depends on the relevant BES scope, categorization,
registration, and standard-specific requirements. These standards
must not be assumed to apply to every energy facility or
petrochemical organization.

Official reference:
https://www.nerc.com/standards/reliability-standards/cip

| Reference | General subject | URAI relevance | Current evidence and gap |
|---|---|---|---|
| CIP-002 | BES Cyber System categorization | Asset criticality and system context | Synthetic asset identifiers and graph relationships exist. No BES categorization is performed. |
| CIP-003 | Security management controls | Governance and responsibility | Human oversight and safety boundaries are documented. No entity security management program is implemented. |
| CIP-004 | Personnel and training | Authorized human review | Human approval is required by the prototype contract. Personnel identity, training, and authorization are not verified. |
| CIP-005 | Electronic Security Perimeters | Network boundary context | Synthetic zone-crossing evidence is represented. No electronic security perimeter is implemented or assessed. |
| CIP-006 | Physical Security of BES Cyber Systems | Physical access and facility security context | No physical access control or facility security control is implemented or assessed. |
| CIP-007 | System security management | System security monitoring and management | Synthetic event features support research analysis. No BES system security management controls are implemented. |
| CIP-008 | Incident reporting and response planning | Incident investigation and response workflow | The project contains investigation guidance. It does not perform regulatory incident reporting or execute a BES response plan. |
| CIP-009 | Recovery plans | Recovery and resilience context | Synthetic backup and recovery-related evidence exists. No BES recovery plan is implemented or validated. |
| CIP-010 | Configuration change management and vulnerability assessments | Configuration and change evidence | Synthetic configuration-related evidence may support investigation. No formal CIP-010 process or assessment is implemented. |
| CIP-011 | Information protection | Sensitive information handling | API audit records omit raw observable input and site identifiers. No formal BES information protection program is established. |
| CIP-012 | Communications between control centers | Control-center communication context | No control-center communication security is implemented or assessed. |
| CIP-013 | Supply chain risk management | Model and dependency provenance | Model artifact checksums and provenance records exist. No formal BES supply-chain risk management program is implemented. |
| CIP-014 | Physical Security | Physical security context for applicable transmission facilities | No physical security risk assessment or mitigation plan is implemented. |
| CIP-015 | Internal network security monitoring | Internal network visibility | Synthetic network and relationship features exist. No live BES internal network monitoring capability is provided. |

The table is a conceptual relevance guide, not a control-by-control
compliance crosswalk. CIP-015-1 and CIP-015-2 are listed by NERC
as subject to future enforcement as of this document date. Their
implementation timelines and applicability must be checked against
current official NERC materials. Other standards also have
version-specific effective and enforcement dates. Applicability and
current enforceability must be checked against the official NERC
standard and the organization's regulatory scope.

Current official status reference:
https://www.nerc.com/standards/reliability-standards/cip

No NERC CIP compliance or certification is claimed.

## 4. Infosys Responsible AI Toolkit

Official references:

- https://github.com/Infosys/Infosys-Responsible-AI-Toolkit
- https://www.infosys.com/services/data-ai-topaz/offerings/responsible-ai-toolkit.html

The Infosys Responsible AI Toolkit is an open-source collection
of technical guardrails covering areas including safety, security,
privacy, explainability, fairness, and bias.

URAI's existing Responsible AI work addresses related principles:

| Responsible AI area | URAI evidence | Limitation |
|---|---|---|
| Explainability | Component score transparency and threshold visibility | Not full-ensemble SHAP or causal explanation. |
| Fairness and bias | Energy and petrochemical evaluation slices | Small sample; no reliable fairness conclusion. |
| Safety | Synthetic-only mode, human approval, no real action | Not production OT safety validation. |
| Privacy and security | Request validation, reserved truth-field rejection, restricted audit logging | Not a complete production security or privacy program. |
| Accountability | Timestamped request and trace identifiers, outcome and status metadata | Not immutable or tamper-evident; retention and access controls are not established. |

**Integration status:** Direct integration of the Infosys toolkit,
its APIs, or its guardrail models has not been established in URAI.
The toolkit is referenced as an external implementation resource,
not as a dependency or completed project deliverable.

## 5. Relationship to MITRE ATT&CK for ICS

The separate document
`mitre_attack_ics_mapping.md` maps selected ATT&CK for ICS
techniques to synthetic evidence and project features.

That mapping is contextual evidence documentation only. It does
not establish validated technique detection or coverage of the
MITRE ATT&CK for ICS matrix.

Reference:
https://attack.mitre.org/matrices/ics/

## 6. Existing Responsible AI implementation documents

The following documents contain implementation-level detail:

- `responsible_ai_explainability.md`
- `responsible_ai_fairness_bias.md`
- `responsible_ai_safety_privacy.md`
- `responsible_ai_accountability.md`
- `final_review_2026_10_15/04_RESPONSIBLE_AI_AND_LIMITATIONS.md`

The model evaluation evidence and limitations are documented in
`ai_model_benchmarking.md`.

## 7. Overall assessment

URAI uses several design principles relevant to industrial
cybersecurity and responsible AI: human oversight, evidence
traceability, input validation, explicit uncertainty, restricted
logging, and synthetic-only operation.

However, standards conformity requires substantially more than
feature or documentation references. It requires a defined
organizational and system scope, applicable requirements,
implemented controls, objective evidence, and independent
assessment where appropriate.

**Final status:** Reference mapping documented. Formal ISA/IEC
62443 assessment, NERC CIP applicability assessment, Infosys
Toolkit integration, and regulatory compliance have not been
established.
