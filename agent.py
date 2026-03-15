import google.generativeai as genai
import os
from dotenv import load_dotenv
import json
from datetime import datetime
from knowledge_base import create_knowledge_base, search_incidents

load_dotenv()

class IncidentResponseAgent:
    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            api_key = "test-placeholder"  # CI environment fallback
        if api_key:
            genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel("gemini-2.5-flash-lite")
        self.incident_history = []
        self.kb_collection = create_knowledge_base()
    
    def fetch_logs(self, service_name: str):
        """Simulate fetching logs from a service"""
        mock_logs = {
            "api-service": [
                "2024-03-07 02:15:03 ERROR [api-service] Connection timeout to database",
                "2024-03-07 02:15:05 ERROR [api-service] Unable to connect to primary database",
                "2024-03-07 02:15:10 ERROR [api-service] Switching to read-only mode",
                "2024-03-07 02:15:12 ERROR [api-service] Request queue overflowing",
                "2024-03-07 02:15:15 CRITICAL [api-service] Service degradation detected"
            ],
            "database": [
                "2024-03-07 02:14:55 WARNING [db] High memory usage: 85%",
                "2024-03-07 02:15:00 ERROR [db] Out of memory exception",
                "2024-03-07 02:15:02 CRITICAL [db] Process killed due to OOM",
                "2024-03-07 02:15:05 ERROR [db] Connection pool exhausted"
            ],
            "cache-layer": [
                "2024-03-07 02:15:08 WARNING [cache] Redis connection slow",
                "2024-03-07 02:15:10 ERROR [cache] Cache miss rate: 95%",
                "2024-03-07 02:15:12 CRITICAL [cache] Redis instance unreachable"
            ]
        }
        return mock_logs.get(service_name, [])
    
    def fetch_metrics(self, service_name: str):
        """Simulate fetching metrics"""
        metrics = {
            "api-service": {
                "error_rate": "45%",
                "latency_p99": "5000ms",
                "requests_per_sec": "100 (down from 5000)",
                "cpu_usage": "95%",
                "memory_usage": "92%"
            },
            "database": {
                "connection_count": "500/100 (MAXED)",
                "memory_usage": "98%",
                "query_latency": "15s (avg)",
                "replication_lag": "N/A - offline"
            }
        }
        return metrics.get(service_name, {})
    
    def search_knowledge_base(self, query: str, kb_docs: list):
            """Search similar past incidents using ChromaDB semantic search"""
            results = search_incidents(self.kb_collection, query, n_results=3)
            return results
    
    def reason_about_incident(self, alert_data: dict, kb_results: list):
        """Use Gemini to reason about root cause"""
        logs = self.fetch_logs(alert_data["service"])
        metrics = self.fetch_metrics(alert_data["service"])
        
        past_incidents = "\n".join([f"- {doc['title']}: {doc['solution']}" for doc in kb_results])
        
        prompt = f"""
You are an expert Site Reliability Engineer (SRE) analyzing a production incident.

ALERT:
- Service: {alert_data['service']}
- Message: {alert_data['alert_message']}
- Time: {alert_data['timestamp']}

LOGS FROM SERVICE:
{chr(10).join(logs)}

CURRENT METRICS:
{json.dumps(metrics, indent=2)}

SIMILAR PAST INCIDENTS (from knowledge base):
{past_incidents if past_incidents else "No similar incidents found"}

Your task:
1. Analyze the logs and metrics
2. Identify the ROOT CAUSE (be specific)
3. Suggest 3 immediate remediation steps
4. Estimate time to recover
5. Rate confidence level (HIGH/MEDIUM/LOW)

Format your response as JSON with keys: root_cause, remediation_steps (list), estimated_recovery_time, confidence_level, reasoning
"""
        
        response = self.model.generate_content(prompt)
        
        try:
            response_text = response.text
            json_start = response_text.find('{')
            json_end = response_text.rfind('}') + 1
            json_str = response_text[json_start:json_end]
            analysis = json.loads(json_str)
        except:
            analysis = {
                "root_cause": response.text[:200],
                "remediation_steps": ["Check logs", "Review metrics", "Restart service"],
                "estimated_recovery_time": "15-30 minutes",
                "confidence_level": "MEDIUM",
                "reasoning": "Unable to parse detailed analysis"
            }
        
        return analysis
    
    def generate_incident_report(self, alert_data: dict, analysis: dict):
        """Generate a structured incident report"""
        report = {
            "incident_id": f"INC-{datetime.now().strftime('%Y%m%d%H%M%S')}",
            "timestamp": datetime.now().isoformat(),
            "affected_service": alert_data["service"],
            "severity": alert_data.get("severity", "CRITICAL"),
            "alert_message": alert_data["alert_message"],
            "detected_root_cause": analysis.get("root_cause", "Unknown"),
            "confidence": analysis.get("confidence_level", "LOW"),
            "remediation_steps": analysis.get("remediation_steps", []),
            "estimated_recovery_time": analysis.get("estimated_recovery_time", "Unknown"),
            "reasoning": analysis.get("reasoning", ""),
            "status": "OPEN"
        }
        return report
    
    def run_agent(self, alert_data: dict, knowledge_base: list):
        """Main agent orchestration"""
        print(f"\n🚨 INCIDENT DETECTED: {alert_data['alert_message']}")
        print(f"⏱️  Timestamp: {alert_data['timestamp']}")
        print("\n🔍 Agent analyzing...\n")
        
        kb_results = self.search_knowledge_base(alert_data["alert_message"], knowledge_base)
        analysis = self.reason_about_incident(alert_data, kb_results)
        report = self.generate_incident_report(alert_data, analysis)
        
        self.incident_history.append(report)
        
        return report