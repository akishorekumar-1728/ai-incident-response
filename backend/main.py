from fastapi import FastAPI
from fastapi.responses import Response
from fastapi.middleware.cors import CORSMiddleware 
from ai.email_alert import send_email_alert
from prometheus_client import generate_latest, CONTENT_TYPE_LATEST

from ai.log_collector import collect_logs
from ai.llm_client import analyze_incident
from ai.incident_report import save_incident
from ai.metrics_collector import collect_metrics
from ai.incident_context import build_incident_context
from ai.app_metrics import (
    incident_counter,
    analysis_time,
    critical_counter
)

from database.db import get_all

app = FastAPI(
    title="AI Incident Response API",
    version="1.0.0"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],

    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {
        "message": "AI Incident Response API is running"
    }


@app.get("/health")
def health():
    return {
        "status": "Healthy"
    }


@app.get("/incidents")
def incidents():

    rows = get_all()

    result = []

    for row in rows:

        result.append({
            "id": row[0],
            "pod": row[1],
            "status": row[2],
            "severity": row[3],
            "analysis": row[4],
            "created_at": row[5]
        })

    return result


# Kubernetes Metrics
@app.get("/k8s-metrics")
def k8s_metrics():

    return {
        "metrics": collect_metrics()
    }


# Prometheus Endpoint
@app.get("/metrics")
def metrics():

    return Response(
        generate_latest(),
        media_type=CONTENT_TYPE_LATEST
    )


@app.get("/analyze")
def analyze():

    incidents = build_incident_context()

    results = []

    for incident in incidents:

        # Increment counter
        incident_counter.inc()

        # Measure AI analysis time
        with analysis_time.time():
            analysis = analyze_incident(incident)

        if "Critical" in analysis:
            critical_counter.inc()

        save_incident(incident, analysis)

        if incident["status"] != "Running":
             send_email_alert(incident, analysis)

        results.append({
            "pod": incident["pod"],
            "status": incident["status"],
            "cpu": incident["cpu"],
            "memory": incident["memory"],
            "analysis": analysis
        })

    return {
        "total_incidents": len(results),
        "results": results
    }