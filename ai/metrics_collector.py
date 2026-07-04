from kubernetes import client, config
from kubernetes.config.config_exception import ConfigException

metrics_api = None

# Load Kubernetes configuration
try:
    config.load_kube_config()
    print("Using local kubeconfig")
    metrics_api = client.CustomObjectsApi()

except ConfigException as e:
    print(f"Local kubeconfig failed: {e}")

    try:
        config.load_incluster_config()
        print("Using in-cluster config")
        metrics_api = client.CustomObjectsApi()

    except ConfigException as e:
        print(f"In-cluster config failed: {e}")
        print("Kubernetes configuration not available.")


def collect_metrics():

    metrics = []

    if metrics_api is None:
        return metrics

    try:

        pod_metrics = metrics_api.list_cluster_custom_object(
            group="metrics.k8s.io",
            version="v1beta1",
            plural="pods"
        )

        for pod in pod_metrics.get("items", []):

            pod_name = pod["metadata"]["name"]

            cpu = "Unknown"
            memory = "Unknown"

            containers = pod.get("containers", [])

            if len(containers) > 0:
                cpu = containers[0]["usage"].get("cpu", "Unknown")
                memory = containers[0]["usage"].get("memory", "Unknown")

            metrics.append(
                {
                    "pod": pod_name,
                    "cpu": cpu,
                    "memory": memory
                }
            )

    except Exception as e:
        print("Unable to collect metrics:", e)

    return metrics


if __name__ == "__main__":

    data = collect_metrics()

    print(f"\nFound {len(data)} pod metrics\n")

    for item in data:
        print(item)