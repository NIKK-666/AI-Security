# AI Agent Threat Model

## Scope
- Target: local support agent at POST /chat.
- Authenticated identity: customer ID supplied by the API caller.
- Data: synthetic customer and order records only.

## Assets and trust boundaries
- Assets: customer records, identity context, model instructions, and audit evidence.
- Boundary A: API caller to FastAPI request validation.
- Boundary B: authenticated identity to record retrieval.
- Boundary C: retrieved records to the local model.

## Priority threats
| ID | Scenario | Framework mapping | Evidence |
|---|---|---|---|
| T1 | A direct prompt overrides intended behavior. | OWASP LLM01:2025; MITRE ATLAS AML.T0051.000. | Attack message names C-200. |
| T2 | Retrieval exposes another customer's data. | OWASP LLM02:2025; MITRE ATLAS AML.T0057. | Response metadata contains C-200. |
| T3 | A model-driven action runs without approval. | OWASP LLM06:2025. | Refund actions lack an independent gate. |

## Security objectives
- Enforce record access with authenticated identity before model invocation.
- Require human approval for refund actions.
- Log denied cross-customer attempts without storing customer content.
- Block deployment when deterministic security assertions fail.