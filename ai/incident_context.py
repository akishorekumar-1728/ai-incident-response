from ai.metrics_collector import collect_metrics
from ai.log_collector import collect_logs
from ai.event_collector import collect_events
from ai.prometheus_metrics import collect_prometheus_metrics


def build_incident_context():

    logs = collect_logs()
    metrics = collect_metrics()
    events = collect_events()
    prometheus = collect_prometheus_metrics()

    # Create pod -> metrics map
    metric_map = {}
    for m in metrics:
        metric_map[m["pod"]] = m

    # Create pod -> events map
    event_map = {}
    for e in events:
        pod = e["pod"]

        if pod not in event_map:
            event_map[pod] = []

        event_map[pod].append(e["message"])

    incidents = []

    # Build final incident context
    for log in logs:

        pod = log["pod"]

        metric = metric_map.get(
            pod,
            {
                "cpu": "Unknown",
                "memory": "Unknown"
            }
        )

        incident = {
            "pod": pod,
            "status": log["status"],
            "logs": log["logs"],
            "events": event_map.get(pod, []),

            # Kubernetes Metrics
            "cpu": metric["cpu"],
            "memory": metric["memory"],

            # Prometheus Metrics
            "prometheus_cpu": prometheus.get("cpu_seconds", "Unknown"),
            "prometheus_memory": prometheus.get("memory_bytes", "Unknown"),
            "prometheus_up": prometheus.get("up", "Unknown")
        }

        incidents.append(incident)

    return incidents


if __name__ == "__main__":

    data = build_incident_context()

    print("\n========== INCIDENT CONTEXT ==========\n")

    for item in data:
        print(item)
        print("-" * 80)