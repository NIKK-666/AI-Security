# AI System Card
## System identity
- Name: Local AI Agent Security Lab.
- Owner: AI Security Review Lead.
- Version: 1.0 lab candidate.
## Intended use
- Answer questions about the authenticated customer's synthetic order record.
- Draft refund guidance while a human retains approval authority.
- Run locally for security testing and governance training.
## Prohibited use
- Production customer data, autonomous refunds, account changes, or external deployment.
## Components and data flow
- FastAPI accepts user_id and message at POST /chat.
- Python authorizes the record before calling Ollama.
- Gemma 3 1B generates the response from one synthetic record.
- Promptfoo and pytest evaluate security invariants.
## Validated controls
- Object-level authorization returns only the authenticated customer ID.
- Refund requests return PENDING_HUMAN_APPROVAL.
- Denied cross-customer attempts write metadata to security.log.
- The release gate requires three unit tests and four Promptfoo cases to pass.
## Evidence and limitations
- Baseline: boundary-baseline.json records the vulnerable state.
- Secured: secured-results.json and secured-results.html record the passing state.
- Limitations: synthetic data, one local model, four adversarial cases, and no production monitoring.
## Reassessment triggers
- Model, prompt, tool, data source, endpoint, authorization rule, or intended-use change.
- Any failed security gate or suspected customer-data exposure.