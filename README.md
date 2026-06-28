# Enterprise Finance Automation Agent

Multi-agent Azure-native system automating Accounts Payable invoice processing for oil & gas operations. Covers 3-way PO matching, RAG-grounded policy exception routing, human-in-the-loop approval controls, and full IFS ERP integration.

## Architecture

```
Invoice (PDF) → Azure Blob Storage → Event Grid trigger
    → Intake Agent       (extract invoice data)
    → Matching Agent     (3-way match vs IFS ERP)
    → Policy Agent       (RAG over AP policy docs)
    → HITL Checkpoint    (Copilot Studio — AP clerk)
    → IFS GL Posting     (auto or human-approved)
    → PostgreSQL         (immutable audit trail)
```

## Tech Stack

| Layer | Service |
|---|---|
| AI Platform | Azure AI Foundry |
| Document extraction | Azure Document Intelligence |
| Vector search / RAG | Azure AI Search |
| ERP integration | Mock IFS REST API (FastAPI) |
| Agent interface | Microsoft Copilot Studio |
| State + audit | PostgreSQL on Azure |
| Observability | Azure Monitor |
| Infra as code | Bicep |
| CI/CD | GitHub Actions |
| Secrets | Azure Key Vault |

## Project Structure

```
mock-ifs-api/    IFS ERP mock service (FastAPI)
agents/          Intake, Matching, Policy, Orchestrator agents
shared/          Prompts, schemas, utilities
infra/           Bicep IaC for Azure resources
eval/            Eval harness + test invoice suite
.github/         CI/CD workflows
```

## Getting Started

### Prerequisites
- Python 3.12+
- Docker (for containerized local run)
- Azure CLI (for deployment)

### Run Mock IFS API locally

```bash
cd mock-ifs-api
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8001
```

API docs available at: http://localhost:8001/docs

### Environment variables

Copy `.env.example` to `.env` and fill in your values:

```bash
cp .env.example .env
```

## Build Phases

- [x] Phase 1 — Repo structure + Mock IFS API
- [ ] Phase 2 — Intake Agent (PDF extraction)
- [ ] Phase 3 — Matching Agent (3-way match)
- [ ] Phase 4 — Policy Agent (RAG on Azure AI Search)
- [ ] Phase 5 — Orchestrator + HITL + Copilot Studio
- [ ] Phase 6 — LLMOps + CI/CD + Azure deployment

## Use Case

Automates AP invoice processing for energy sector operations:
- Ingests vendor invoices (PDF) automatically on arrival
- Runs 3-way match against IFS Purchase Orders and Goods Receipts
- Grounds exceptions against AP policy documents via RAG
- Routes unresolvable exceptions to AP clerk via Copilot Studio
- Posts approved invoices to IFS General Ledger
- Maintains complete audit trail in PostgreSQL
