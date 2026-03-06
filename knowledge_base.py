import chromadb
import json

def create_knowledge_base():
    """Create a vector database of past incidents"""
    
    client = chromadb.Client()
    collection = client.get_or_create_collection(name="incidents")
    
    past_incidents = [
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
    
    for incident in past_incidents:
        collection.add(
            ids=[incident["id"]],
            documents=[incident["content"]],
            metadatas=[{
                "title": incident["title"],
                "solution": incident["solution"]
            }]
        )
    
    return collection

def search_incidents(collection, query: str, n_results: int = 3):
    """Search for similar incidents"""
    results = collection.query(
        query_texts=[query],
        n_results=n_results
    )
    
    incidents = []
    if results and results["ids"]:
        for i, doc_id in enumerate(results["ids"][0]):
            incidents.append({
                "id": doc_id,
                "content": results["documents"][0][i],
                "title": results["metadatas"][0][i]["title"],
                "solution": results["metadatas"][0][i]["solution"]
            })
    
    return incidents