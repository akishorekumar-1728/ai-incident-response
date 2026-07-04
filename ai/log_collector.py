from kubernetes import client, config
from kubernetes.client.exceptions import ApiException
from kubernetes.config.config_exception import ConfigException

v1 = None

try:
    config.load_kube_config()
    print("Using local kubeconfig")
    v1 = client.CoreV1Api()

except Exception as e:
    print("Kubernetes not available:", e)


def collect_logs():

    incidents = []

    if v1 is not None:

        try:

            pods = v1.list_namespaced_pod(namespace="default")

            for pod in pods.items:

                pod_name = pod.metadata.name
                status = pod.status.phase

                try:
                    logs = v1.read_namespaced_pod_log(
                        namespace="default",
                        name=pod_name,
                        tail_lines=30
                    )

                except ApiException:
                    logs = "Unable to read logs."

                incidents.append({
                    "pod": pod_name,
                    "status": status,
                    "logs": logs
                })

            if len(incidents) > 0:
                return incidents

        except Exception as e:
            print("Kubernetes connection failed:", e)

    print("Using demo incident...")

    return [
        {
            "pod": "broken-app",
            "status": "ImagePullBackOff",
            "logs": """
Error pulling image.
Back-off pulling image.
Container failed to start.
"""
        }
    ]


if __name__ == "__main__":

    data = collect_logs()

    print(data)