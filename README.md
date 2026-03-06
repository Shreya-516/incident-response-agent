# Autonomous Incident Response Agent

## 🚀 Overview

An AI-powered autonomous agent that detects production incidents, analyzes root causes, and generates structured incident reports **automatically** — without human intervention.

When a production alert fires, the agent:
- Fetches logs from affected services
- Searches a knowledge base of past incidents (RAG)
- Uses Gemini AI to reason about root cause
- Generates step-by-step remediation steps
- Outputs a structured incident report

**All in under 5 minutes. Automatically.**

---

## 🏗️ Architecture
```
Schedule Trigger (n8n)
    ↓
Mock Alert Generator (Code)
    ↓
HTTP Request to Python API
    ↓
Incident Response Agent (Python)
    ├── Fetch Logs
    ├── Fetch Metrics
    ├── Search Knowledge Base (ChromaDB)
    ├── Reasoning Loop (Gemini AI)
    └── Generate Report
    ↓
Streamlit Dashboard (Visualization)
```

---

## 📊 Tech Stack

| Component | Technology | Purpose |
|-----------|-----------|---------|
| **Orchestration** | n8n | Workflow automation & scheduling |
| **API Server** | Flask + Python | Agent logic & API endpoints |
| **LLM** | Google Gemini 2.5 Flash Lite | Root cause analysis & reasoning |
| **Knowledge Base** | ChromaDB | Vector database for past incidents (RAG) |
| **Dashboard** | Streamlit | Real-time visualization |
| **Language** | Python 3.9+ | Core agent implementation |

---

## 🎯 How It Works

### Phase 1: Alert Detection
- n8n Schedule Trigger fires every 5 minutes
- Code node generates mock incident alert with service, message, severity, timestamp

### Phase 2: Data Collection
Agent automatically:
- Fetches logs from affected service
- Retrieves current metrics (CPU, memory, latency, etc.)
- Searches knowledge base for similar past incidents

### Phase 3: AI Reasoning
- Sends all data to Gemini AI
- Gemini analyzes logs + metrics + past incidents
- Identifies root cause with confidence level
- Suggests 3 remediation steps
- Estimates recovery time

### Phase 4: Report Generation
- Structures all findings into JSON report
- Incident ID, timestamp, severity
- Root cause analysis
- Step-by-step remediation
- Confidence level

---

## 📁 Project Structure
```
incident-response-agent/
├── agent.py              # Core agent logic
├── knowledge_base.py     # RAG setup with ChromaDB
├── app.py               # Streamlit dashboard
├── api_server.py        # Flask API server
├── n8n_workflow.json    # n8n workflow definition
├── .env                 # API keys (Gemini)
├── README.md            # This file
└── venv/                # Python virtual environment
```

---

## 🚀 Getting Started

### Prerequisites
- Python 3.9+
- Node.js 16+
- Gemini API key (free tier available)

### Installation

1. **Clone the repository**
```bash
cd incident-response-agent
```

2. **Create virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\Activate.ps1
```

3. **Install dependencies**
```bash
pip install google-generativeai chromadb streamlit python-dotenv requests flask
```

4. **Set up API key**
Create `.env` file:
```
GEMINI_API_KEY=your_gemini_api_key_here
```

5. **Start API server**
```bash
python api_server.py
```

6. **Start Streamlit dashboard** (in new terminal)
```bash
streamlit run app.py
```

7. **Set up n8n workflow**
```bash
n8n start
```
- Open `http://localhost:5678`
- Import `n8n_workflow.json`
- Publish workflow

---

## 🔄 Workflow Execution

### Manual Test (via Streamlit)
1. Open `http://localhost:8501`
2. Select incident scenario from sidebar
3. Click **"Run Agent Analysis"**
4. View generated incident report

### Automated (via n8n)
- Workflow runs every 5 minutes
- Sends alert to Flask API
- Agent analyzes automatically
- View in execution history

---

## 📊 Sample Output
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

## 🧠 Key Features

✅ **Autonomous** - No human clicks required  
✅ **Intelligent** - Uses Gemini AI for reasoning  
✅ **Fast** - Analyzes in <5 minutes  
✅ **Structured** - JSON reports ready for automation  
✅ **Learning** - RAG searches past incidents  
✅ **Scheduled** - Runs automatically via n8n  
✅ **Visible** - Streamlit dashboard shows everything  

---

## 🎓 Why This Matters

Every major tech company (Google, Meta, Amazon, Microsoft) has Site Reliability Engineering teams dealing with this exact problem daily.

**Current state:** On-call engineer wakes up, manually digs through logs for 30+ minutes = thousands of dollars in downtime.

**With this agent:** Incident analyzed in 5 minutes, fix recommended = massive cost savings.

---

## 🔮 Future Enhancements

- [ ] Real log source integration (ELK, Datadog, Splunk)
- [ ] Real metric integration (Prometheus, Grafana)
- [ ] Slack/PagerDuty integration
- [ ] Feedback loop to improve root cause accuracy
- [ ] Multi-service correlation analysis
- [ ] Automatic remediation execution
- [ ] Database persistence for incident history

---

## 📈 Production Deployment

To run in production:

1. Deploy Flask API to cloud (AWS Lambda, GCP Cloud Run, Azure Functions)
2. Deploy Streamlit to Streamlit Cloud or your server
3. Deploy n8n to your server or n8n Cloud
4. Connect real log/metric sources
5. Set up Slack/PagerDuty webhooks for notifications
6. Add database for incident history

---

## 📝 License

MIT

---

## 👤 Author

Built as a demonstration of AI-native incident response automation.

---

## 🤝 Contributing

This is a showcase project. For production use, extend with:
- Real incident data sources
- Machine learning feedback loops
- Advanced multi-service correlation
- Custom remediation scripts

---

**Built with:** Python + Gemini AI + ChromaDB + n8n + Streamlit