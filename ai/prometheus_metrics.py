import os
import requests

# Detect Docker or Local
if os.path.exists("/.dockerenv"):
    PROMETHEUS_URL = "http://prometheus:9090/api/v1/query"
else:
    PROMETHEUS_URL = "http://localhost:9090/api/v1/query"


def query(metric):

    try:

        response = requests.get(
            PROMETHEUS_URL,
            params={"query": metric},
            timeout=5
        )

        response.raise_for_status()

        data = response.json()

        if data.get("status") != "success":
            return "Unavailable"

        result = data["data"]["result"]

        if not result:
            return "Unavailable"

        return result[0]["value"][1]

    except Exception as e:

        print("Prometheus Error:", e)

        return "Unavailable"


def collect_prometheus_metrics():

    return {
        "memory_bytes": query("process_resident_memory_bytes"),
        "cpu_seconds": query("process_cpu_seconds_total"),
        "up": query("up")
    }


if __name__ == "__main__":

    print(collect_prometheus_metrics())