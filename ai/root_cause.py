from kubernetes import client, config

config.load_kube_config()

v1 = client.CoreV1Api()


def analyze_pods():

    pods = v1.list_namespaced_pod(namespace="default")

    print("\n========== ROOT CAUSE ANALYSIS ==========\n")

    for pod in pods.items:

        pod_name = pod.metadata.name
        phase = pod.status.phase

        print("=" * 70)
        print("Pod :", pod_name)
        print("Phase :", phase)

        root_cause = "Healthy"
        severity = "Low"
        recommendation = "No action required"

        if pod.status.container_statuses:

            state = pod.status.container_statuses[0].state

            if state.waiting:

                reason = state.waiting.reason

                if reason == "ImagePullBackOff":
                    root_cause = "Docker image cannot be pulled"
                    severity = "High"
                    recommendation = "Check Docker image name and tag"

                elif reason == "ErrImagePull":
                    root_cause = "Image not found"
                    severity = "High"
                    recommendation = "Verify image exists"

                elif reason == "CrashLoopBackOff":
                    root_cause = "Application crashing repeatedly"
                    severity = "Critical"
                    recommendation = "Check application logs"

                else:
                    root_cause = reason

            elif state.terminated:

                reason = state.terminated.reason

                if reason == "OOMKilled":
                    root_cause = "Out Of Memory"
                    severity = "Critical"
                    recommendation = "Increase memory limit"

        print("Root Cause :", root_cause)
        print("Severity :", severity)
        print("Recommendation :", recommendation)

        print("=" * 70)


if __name__ == "__main__":
    analyze_pods()