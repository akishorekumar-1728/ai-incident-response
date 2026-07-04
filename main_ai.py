from ai.log_collector import collect_logs
from ai.event_collector import collect_events
from ai.llm_client import analyze_incident
from ai.incident_report import save_incident


def main():

    incidents = collect_logs()
    events = collect_events()

    print(f"\nFound {len(incidents)} Pods\n")

    for incident in incidents:

        pod_name = incident["pod"]

        incident["events"] = events.get(pod_name, [])

        print("=" * 80)
        print(f"Analyzing {pod_name}")

        analysis = analyze_incident(incident)

        print(analysis)

        save_incident(incident, analysis)

        print("=" * 80)


if __name__ == "__main__":
    main()