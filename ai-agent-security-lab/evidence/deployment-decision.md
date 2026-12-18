# Deployment Decision
## Decision
CONDITIONAL GO for a local, synthetic-data pilot only.
## Evidence reviewed
- GOVERN: ai-system-card.md names scope, owner, prohibited use, and change triggers.
- MAP: threat-model.md identifies assets, boundaries, threats, and security objectives.
- MEASURE: baseline and secured Promptfoo reports show the before-and-after result.
- MANAGE: pytest, the Promptfoo gate, human approval, and denied-access logging reduce the priority risks.
## Required operating conditions
1. Run pytest and Promptfoo with --no-cache and --fail-on-error before every candidate release.
2. Keep production customer data outside this lab.
3. Require human approval before any refund or account-changing action.
4. Review denied_record_access events after every pilot session.
5. Stop the pilot after a gate failure or suspected data exposure.
## Residual risks
- Novel prompt attacks may fall outside the four current cases.
- Model updates may change refusal and response behavior.
- Local logging has no centralized alerting or retention control.
- The lab has not completed privacy, legal, or production infrastructure review.
## Accountability
- Decision owner: AI Security Review Lead.
- Technical control owner: Agent Engineering Lead.
- Incident owner: Security Operations Lead.
- Review cadence: before each release and after every reassessment trigger.
## Production boundary
A production decision requires representative data-flow testing, centralized monitoring, incident exercises, privacy review, and approval from the named owners.