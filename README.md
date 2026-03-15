# Autonomous Incident Response Agent

An AI-powered autonomous agent that detects production incidents, analyzes root causes, and generates structured incident reports automatically — without human intervention.

When a production alert fires, the agent fetches logs from affected services, searches a knowledge base of past incidents using RAG, uses Gemini AI to reason about the root cause, and outputs a structured report with step-by-step remediation — all in under 5 minutes.

---

## The Problem It Solves

Every large tech company has Site Reliability Engineering teams dealing with this problem daily. When a production system crashes at 2am, an on-call engineer wakes up, manually digs through thousands of log lines, checks dashboards, cross-references past incidents, and figures out what broke — a process that takes 30 minutes to several hours. Every minute of downtime costs companies thousands of dollars. This agent eliminates that manual investigation entirely.

---

## Architecture

```
Schedule Trigger (n8n)
        ↓
Mock Alert Generator (Code Node)
        ↓
HTTP Request to Flask API (localhost:5000/analyze)
        ↓
Incident Response Agent (Python)
        ├── Fetch Logs (from affected service)
        ├── Fetch Metrics (CPU, memory, latency, connections)
        ├── Search Knowledge Base (ChromaDB semantic search)
        ├── Reasoning Loop (Gemini AI)
        └── Generate Structured Report
        ↓
Streamlit Dashboard (Visualization)
```

---

## What Each File Does

| File | Role | Description |
|------|------|-------------|
| `agent.py` | Core Agent | Fetches logs and metrics, searches ChromaDB for similar past incidents, sends everything to Gemini for root cause analysis, generates structured incident report |
| `knowledge_base.py` | RAG Memory | Stores 4 past incidents in ChromaDB as vector embeddings. Enables semantic search — finds similar incidents by meaning, not just keywords |
| `api_server.py` | Flask Backend | Exposes the agent as a REST endpoint so n8n can trigger it automatically via HTTP |
| `app.py` | Streamlit Dashboard | Visual interface for manual testing — select an incident scenario, click run, view the full report |
| `n8n_workflow.json` | Automation Config | n8n workflow definition — schedule trigger fires every 5 minutes, generates mock alert, calls Flask API |

---

## Incident Report Structure

Every report produced contains:

- **Incident ID** — unique identifier with timestamp
- **Affected Service** — which service triggered the alert
- **Severity** — CRITICAL / HIGH / MEDIUM
- **Detected Root Cause** — specific diagnosis backed by log and metric evidence
- **Confidence Level** — HIGH / MEDIUM / LOW
- **Remediation Steps** — 3 immediate actionable fix steps
- **Estimated Recovery Time** — time to restore service
- **Reasoning** — full chain of thought explaining the diagnosis
- **Status** — OPEN / RESOLVED

---

## Tech Stack

- **Python** — Core application language
- **Google Gemini API** (`gemini-2.5-flash-lite`) — Root cause analysis and reasoning
- **ChromaDB** — Vector database for semantic search over past incidents (RAG)
- **Flask** — REST API backend for programmatic access
- **Streamlit** — Interactive dashboard for manual use
- **n8n** — Workflow orchestration and automated scheduling
- **python-dotenv** — Secure API key management

---

## How RAG Works Here

RAG (Retrieval Augmented Generation) is used to give the agent institutional memory of past incidents:

1. 4 historical incidents are stored in ChromaDB as vector embeddings
2. When a new alert fires, ChromaDB semantically searches for the most similar past incidents
3. Those past incidents — including their solutions — are included in the Gemini prompt
4. Gemini reasons over current logs + metrics + past incident patterns together

This means the agent gets smarter over time as more incidents are added to the knowledge base.

---

## Incident Scenarios Supported

| Scenario | Service | What Happened |
|----------|---------|---------------|
| Database Out of Memory | database | OOM exception, connection pool exhausted, memory at 98% |
| Cache Layer Failure | cache-layer | Redis unreachable, cache miss rate at 95% |
| API Timeout Cascade | api-service | Error rate 45%, latency 5000ms, requests dropping |

---

## Sample Output

```json
{
  "incident_id": "INC-20260307004622",
  "timestamp": "2026-03-07T00:46:22.634748",
  "affected_service": "database",
  "severity": "CRITICAL",
  "alert_message": "Database process killed due to out of memory exception",
  "detected_root_cause": "Out of Memory exception triggered by sustained high memory usage (98%) and exhausted connection pool (500/100)",
  "confidence": "HIGH",
  "remediation_steps": [
    "Restart the database process to clear memory and reset connection limits",
    "Investigate and address the cause of sustained high memory usage",
    "Review and potentially increase connection pool size"
  ],
  "estimated_recovery_time": "15-30 minutes",
  "status": "OPEN"
}
```

---

## Known Limitations and Future Improvements

- **Mock data:** Logs and metrics are currently hardcoded simulations. Production improvement would connect to real sources — Datadog, Splunk, Prometheus, or Grafana.
- **Alert delivery:** n8n currently stores reports in execution logs. Adding a Slack or PagerDuty node would notify on-call engineers automatically.
- **Knowledge base growth:** Currently stores 4 past incidents. A feedback loop where resolved incidents are automatically added to ChromaDB would make the agent progressively more accurate.
- **Single service analysis:** Current implementation analyzes one service at a time. Multi-service correlation — detecting cascading failures across services — would be a significant production enhancement.

---

## Project Structure

```
incident-response-agent/
│
├── agent.py              # Core agent logic — reasoning and report generation
├── knowledge_base.py     # ChromaDB RAG setup and semantic search
├── app.py                # Streamlit dashboard — interactive frontend
├── api_server.py         # Flask backend — exposes agent as REST endpoint
├── n8n_workflow.json     # n8n workflow definition for automated scheduling
├── .env                  # API keys (not committed to version control)
├── .gitignore            # Excludes venv, .env, chroma_data, __pycache__
└── README.md
```

---

## Author

Shreya | B.Tech CSE | [GitHub](https://github.com/Shreya-516)