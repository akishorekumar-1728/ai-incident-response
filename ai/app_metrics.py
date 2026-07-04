from prometheus_client import Counter, Histogram

incident_counter = Counter(
    "ai_incidents_total",
    "Total AI incidents analyzed"
)

critical_counter = Counter(
    "critical_incidents_total",
    "Total critical incidents"
)

analysis_time = Histogram(
    "ai_analysis_seconds",
    "AI analysis execution time"
)