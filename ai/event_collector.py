from kubernetes import client, config
from kubernetes.config.config_exception import ConfigException

v1 = None

# Load Kubernetes configuration
try:
    config.load_kube_config()
    print("Using Local kubeconfig")
    v1 = client.CoreV1Api()

except ConfigException as e:
    print(f"Local kubeconfig failed: {e}")

    try:
        config.load_incluster_config()
        print("Using In-Cluster Kubernetes Config")
        v1 = client.CoreV1Api()

    except ConfigException as e:
        print(f"In-Cluster config failed: {e}")
        print("Kubernetes configuration not available.")


def collect_events():

    events_list = []

    if v1 is None:
        return events_list

    try:

        events = v1.list_namespaced_event(namespace="default")

        for event in events.items:

            if (
                event.involved_object
                and event.involved_object.kind == "Pod"
            ):

                events_list.append(
                    {
                        "pod": event.involved_object.name,
                        "message": event.message or "",
                        "reason": event.reason or "",
                        "type": event.type or ""
                    }
                )

    except Exception as e:
        print("Unable to collect events:", e)

    return events_list


if __name__ == "__main__":

    data = collect_events()

    print(f"\nFound {len(data)} events\n")

    for event in data:
        print(event)