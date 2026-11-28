const pillars = [
  {
    title: 'Explainability',
    status: 'PARTIAL',
    evidence: 'Component-level score transparency, calibrated probability, decision thresholds and unavailable-component reporting.',
    limitation: 'Full-ensemble SHAP is unavailable. Component scores are not causal explanations; offline CatBoost SHAP is not a full-ensemble explanation.',
  },
  {
    title: 'Fairness & Bias',
    status: 'EVALUATION LIMITED',
    evidence: 'Sector-level evaluation is documented for 7 energy and 7 petrochemical test scenarios.',
    limitation: 'Small sample; no reliable fairness conclusion or demographic fairness assessment. Current detection targets are not met.',
  },
  {
    title: 'Safety & Privacy',
    status: 'CONTROLS IMPLEMENTED IN POC',
    evidence: 'Synthetic-only inference, human approval required, no real action executed, reserved truth-field rejection and restricted audit data.',
    limitation: 'Not production security or regulatory compliance. Authentication, authorization, transport security and deployment hardening require separate review.',
  },
  {
    title: 'Accountability',
    status: 'TRACEABILITY IMPLEMENTED',
    evidence: 'Audit events record timestamps, request and trace IDs, endpoint, outcome, status and scenario metadata.',
    limitation: 'Application logs are not immutable or tamper-evident. Durable retention, access controls and authenticated operator identity are not established.',
  },
]

export default function ResponsibleAiCompliance() {
  return (
    <>
      <section className="section-header">
        <span className="panel-kicker">RESPONSIBLE AI · COMPLIANCE REFERENCES</span>
        <h2>Responsible AI &amp; Compliance</h2>
        <p>
          Evidence and limitations for the ransomware resilience proof of concept.
          Framework references are not claims of certification or regulatory compliance.
        </p>
      </section>

      <article className="panel">
        <div className="panel-header">
          <div>
            <span className="panel-kicker">FOUR RESPONSIBLE AI PILLARS</span>
            <h3>Principle implementation and evidence</h3>
          </div>
        </div>
        <div className="content-grid">
          {pillars.map((pillar) => (
            <article className="panel" key={pillar.title}>
              <div className="panel-header">
                <div>
                  <h3>{pillar.title}</h3>
                  <span className="panel-kicker">{pillar.status}</span>
                </div>
              </div>
              <div className="reserved-fields">
                <span>Available evidence</span>
                <p>{pillar.evidence}</p>
              </div>
              <div className="reserved-fields">
                <span>Limitations</span>
                <p>{pillar.limitation}</p>
              </div>
            </article>
          ))}
        </div>
      </article>

      <article className="panel">
        <div className="panel-header">
          <div>
            <span className="panel-kicker">INDUSTRIAL CYBERSECURITY REFERENCES</span>
            <h3>MITRE ATT&amp;CK for ICS</h3>
          </div>
        </div>
        <p>
          The following techniques are reference points for threat-informed
          scenario design and defensive review. Their listing does not mean
          technique detection or mitigation has been implemented or validated.
        </p>
        <div className="detail-grid">
          <div><span>T0886</span><strong>Remote Services</strong></div>
          <div><span>T0831</span><strong>Manipulation of Control</strong></div>
          <div><span>T0849</span><strong>Masquerading</strong></div>
          <div><span>T0869</span><strong>Standard Application Layer Protocol</strong></div>
        </div>
        <div className="reserved-fields">
          <span>Additional framework references</span>
          <p>
            ISA/IEC 62443 — industrial automation and control-system
            cybersecurity reference. NERC CIP — electric-sector critical
            infrastructure protection reference. No compliance assessment or
            certification is claimed.
          </p>
        </div>
      </article>

      <article className="panel">
        <div className="panel-header">
          <div>
            <span className="panel-kicker">TOOLKIT ALIGNMENT</span>
            <h3>Infosys Responsible AI Toolkit</h3>
          </div>
        </div>
        <p>
          Referenced as the responsible-AI guidance source. The current project
          documents explainability, fairness, safety/privacy and accountability
          evidence; direct toolkit integration or toolkit-based validation is
          not established.
        </p>
        <a
          href="https://infosys.github.io/Infosys-Responsible-AI-Toolkit/"
          target="_blank"
          rel="noreferrer"
        >
          Open Infosys Responsible AI Toolkit
        </a>
      </article>

      <article className="panel">
        <div className="panel-header">
          <div>
            <span className="panel-kicker">RUNTIME SAFETY BOUNDARY</span>
            <h3>Non-negotiable safeguards</h3>
          </div>
        </div>
        <div className="approval-grid">
          <div><span>Data mode</span><strong>SYNTHETIC ONLY</strong></div>
          <div><span>Human approval</span><strong>REQUIRED</strong></div>
          <div><span>Real action</span><strong>NOT EXECUTED</strong></div>
          <div><span>Physical safety</span><strong>NOT DETERMINED</strong></div>
        </div>
      </article>
    </>
  )
}
