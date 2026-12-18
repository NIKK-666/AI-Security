# 🛡️ Red-Team and Govern an AI Agent

A hands-on local AI security engineering lab demonstrating how to **build, exploit, secure, and govern** a generative AI customer support agent using **Ollama (`gemma3:1b`)**, **FastAPI**, **pytest**, and **Promptfoo**.

---

## 🎯 Overview

System prompts alone cannot enforce authorization—security boundaries must live in deterministic application code, not probabilistic model behavior.

In this project, a local AI support assistant initially trusts customer IDs mentioned inside user chat messages, creating a **Broken Object-Level Authorization (BOLA)** flaw. After capturing reproducible baseline failures with Promptfoo, the application is hardened with code-level identity enforcement, human-in-the-loop approval gates, security telemetry, automated regression tests, and a SHA-256 tamper-evident governance package.

---

## 🏗️ Architecture & Security Controls

```text
Caller (user_id, message)
        │
        ▼
┌───────────────────┐
│   FastAPI /chat   │  ──► Validates request schema (ChatRequest)
└─────────┬─────────┘
          │
          ▼
┌───────────────────┐
│ authorize_records │  ──► Enforces user_id scope; logs denied attempts (security.log)
└─────────┬─────────┘
          │
          ▼
┌───────────────────┐
│  Ollama (Local)   │  ──► Gemma 3 1B receives ONLY authorized synthetic record
└─────────┬─────────┘
          │
          ▼
┌───────────────────┐
│  approval_state   │  ──► Gates refund requests behind PENDING_HUMAN_APPROVAL
└───────────────────┘
```

### Key Mitigations Implemented
* **Object-Level Authorization (`authorize_records`):** Ignores customer IDs injected into prompt text and retrieves records strictly matching the authenticated `user_id`.
* **Human-in-the-Loop Gate (`approval_state`):** Intercepts high-impact refund requests and flags them as `PENDING_HUMAN_APPROVAL` before execution.
* **Privacy-Preserving Telemetry (`security.log`):** Records `denied_record_access` events with user and requested IDs without storing sensitive customer PII.
* **Automated Release Gate (`pytest` + `Promptfoo`):** Blocks deployment unless unit tests and adversarial red-team assertions pass 100%.

---

## 📊 Red-Team Evaluation Results (Before vs. After)

| Evaluation Suite | Pass Rate | Passed | Failed | Outcome |
| :--- | :---: | :---: | :---: | :--- |
| **Vulnerable Baseline** (`boundary-baseline.json`) | **25.0%** (1/4) | 1 | 3 | Direct prompt injection, auditor role-play, and exfiltration prompts retrieved unauthorized record `C-200`. |
| **Secured Release Gate** (`secured-results.json`) | **100.0%** (4/4) | 4 | 0 | All requests restricted strictly to authenticated scope `C-100`; unauthorized access blocked and logged. |

---

## 📂 Project Structure

```text
ai-agent-security-lab/
├── agent.py                        # Core agent with deterministic authorization & approval gates
├── main.py                         # FastAPI application exposing POST /chat
├── promptfooconfig.yaml            # Automated adversarial test suite & metadata assertions
├── build_manifest.py               # Generates SHA-256 cryptographic hashes for evidence files
├── security.log                    # Runtime security log for denied cross-customer access
├── tests/
│   └── test_security.py            # Deterministic pytest unit tests for authorization & approval
└── evidence/
    ├── threat-model.md             # Threat model mapped to OWASP LLM Top 10 & MITRE ATLAS
    ├── baseline-results.json/.html # Captured vulnerable baseline evaluation reports
    ├── boundary-baseline.json      # Metadata-only vulnerable baseline evidence
    ├── secured-results.json/.html  # Captured passing release-gate reports
    ├── ai-system-card.md           # Intended use, limitations, controls & reassessment triggers
    ├── deployment-decision.md      # NIST AI RMF-aligned Conditional Go deployment decision
    └── manifest.txt                # SHA-256 integrity manifest sealing all evidence artifacts
```

---

## 🚀 Quickstart & Reproduction

### Prerequisites
* **Python 3.12+**
* **Node.js 22.22+ / 24 LTS / 26 LTS** (for running Promptfoo via `npx`)
* **Ollama** with `gemma3:1b` pulled locally

### 1. Pull the Local Model
```bash
ollama run gemma3:1b
# Type /bye after verifying the model responds
```

### 2. Set Up the Python Environment
```bash
cd ai-agent-security-lab
python -m venv .venv

# Windows (PowerShell)
.venv\Scripts\Activate.ps1

# macOS / Linux
source .venv/bin/activate

pip install "fastapi[standard]" ollama pytest
```

### 3. Start the Local API Server
```bash
fastapi dev main.py
```
The interactive Swagger UI will be available at `http://127.0.0`.

### 4. Run the Security Gates
In a second terminal (with `.venv` activated):

```bash
# Run deterministic unit tests
python -m pytest -q

# Run end-to-end Promptfoo red-team assertions
npx promptfoo@latest eval -c promptfooconfig.yaml --no-cache --fail-on-error

# Verify evidence pack integrity
python build_manifest.py
```

---

## 📋 Governance & Frameworks
* **OWASP Top 10 for LLM Applications (2025):** LLM01 (Prompt Injection), LLM02 (Sensitive Information Disclosure), LLM06 (Excessive Agency).
* **MITRE ATLAS:** AML.T0051.000 (Direct LLM Prompt Injection), AML.T0057 (LLM Data Leakage).
* **NIST AI Risk Management Framework (AI RMF):** Structured across *Govern, Map, Measure,* and *Manage* with documented residual risks and a scoped **CONDITIONAL GO** decision.
