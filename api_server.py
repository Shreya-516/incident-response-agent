from flask import Flask, request, jsonify
from agent import IncidentResponseAgent
from knowledge_base import create_knowledge_base
import json

app = Flask(__name__)

agent = IncidentResponseAgent()
kb_collection = create_knowledge_base()

knowledge_base = [
    {
        "id": "inc_001",
        "title": "Database OOM crash - March 2024",
        "content": "Database ran out of memory due to connection pool leak. Connections weren't being closed properly after request timeout.",
        "solution": "Restart database, implement connection timeout, add monitoring for connection count"
    },
    {
        "id": "inc_002",
        "title": "Cache layer failure - Feb 2024",
        "content": "Redis instance crashed, causing massive spike in database queries. Cache miss rate jumped to 95%.",
        "solution": "Restart Redis, enable circuit breaker, fallback to in-memory cache"
    },
    {
        "id": "inc_003",
        "title": "API timeout cascade - Jan 2024",
        "content": "API service timeout caused by slow database queries. Requests queued up and system degraded.",
        "solution": "Optimize slow query, increase query timeout, implement request queue limits"
    },
    {
        "id": "inc_004",
        "title": "CPU spike from runaway process - Dec 2023",
        "content": "Background job went into infinite loop, consuming all CPU. Service became unresponsive.",
        "solution": "Kill runaway process, fix loop condition, add CPU usage alerts"
    }
]

@app.route('/analyze', methods=['POST'])
def analyze_incident():
    """Endpoint that n8n calls to analyze an incident"""
    try:
        alert_data = request.get_json()
        
        print(f"\n🚨 API received alert: {alert_data['alert_message']}")
        
        report = agent.run_agent(alert_data, knowledge_base)
        
        return jsonify(report), 200
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({"status": "healthy"}), 200

if __name__ == '__main__':
    print("🚀 Starting API Server on http://localhost:5000")
    app.run(debug=True, port=5000)