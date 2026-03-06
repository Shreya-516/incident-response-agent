import streamlit as st
import json
from agent import IncidentResponseAgent
from knowledge_base import create_knowledge_base, search_incidents
from datetime import datetime

st.set_page_config(
    page_title="Autonomous Incident Response Agent",
    page_icon="🚨",
    layout="wide"
)

st.title("🚨 Autonomous Incident Response Agent")
st.markdown("*Powered by Gemini AI + RAG + Agentic Reasoning*")

if "kb_collection" not in st.session_state:
    st.session_state.kb_collection = create_knowledge_base()
    st.session_state.agent = IncidentResponseAgent()

st.sidebar.header("📋 Incident Scenarios")
scenario = st.sidebar.selectbox(
    "Choose an incident to simulate:",
    [
        "Database Out of Memory",
        "Cache Layer Failure",
        "API Timeout Cascade"
    ]
)

scenarios = {
    "Database Out of Memory": {
        "service": "database",
        "alert_message": "Database process killed due to out of memory exception",
        "severity": "CRITICAL",
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    },
    "Cache Layer Failure": {
        "service": "cache-layer",
        "alert_message": "Redis instance unreachable, cache miss rate at 95%",
        "severity": "CRITICAL",
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    },
    "API Timeout Cascade": {
        "service": "api-service",
        "alert_message": "API response times spiking, error rate at 45%",
        "severity": "CRITICAL",
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
}

alert_data = scenarios[scenario]

col1, col2 = st.columns(2)

with col1:
    st.subheader("📊 Alert Details")
    st.write(f"**Service:** {alert_data['service']}")
    st.write(f"**Message:** {alert_data['alert_message']}")
    st.write(f"**Severity:** {alert_data['severity']}")
    st.write(f"**Time:** {alert_data['timestamp']}")

with col2:
    st.subheader("📈 Current Metrics")
    metrics = st.session_state.agent.fetch_metrics(alert_data["service"])
    for key, value in metrics.items():
        st.write(f"**{key}:** {value}")

st.markdown("---")

if st.button("🚀 Run Agent Analysis", key="run_agent"):
    st.info("🔍 Agent is analyzing the incident...")
    
    knowledge_base = [
        {
            "id": "inc_001",
            "title": "Database OOM crash",
            "content": "Database ran out of memory due to connection pool leak",
            "solution": "Restart database, implement connection timeout"
        },
        {
            "id": "inc_002",
            "title": "Cache layer failure",
            "content": "Redis instance crashed, cache miss rate jumped to 95%",
            "solution": "Restart Redis, enable circuit breaker"
        },
        {
            "id": "inc_003",
            "title": "API timeout cascade",
            "content": "API timeout caused by slow database queries",
            "solution": "Optimize queries, increase timeout"
        }
    ]
    
    report = st.session_state.agent.run_agent(alert_data, knowledge_base)
    
    st.success("✅ Analysis Complete!")
    
    st.subheader("📋 Incident Report")
    st.json(report)
    
    st.subheader("🔧 Remediation Steps")
    for i, step in enumerate(report["remediation_steps"], 1):
        st.write(f"{i}. {step}")
    
    st.subheader("📊 Analysis Details")
    st.write(f"**Root Cause:** {report['detected_root_cause']}")
    st.write(f"**Confidence:** {report['confidence']}")
    st.write(f"**Estimated Recovery Time:** {report['estimated_recovery_time']}")
    st.write(f"**Reasoning:** {report['reasoning']}")

st.markdown("---")
st.subheader("📜 Incident History")
if st.session_state.agent.incident_history:
    for incident in st.session_state.agent.incident_history:
        st.write(f"**{incident['incident_id']}** - {incident['affected_service']} ({incident['severity']})")
else:
    st.write("No incidents analyzed yet.")