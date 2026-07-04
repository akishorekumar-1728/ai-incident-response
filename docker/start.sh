#!/bin/sh

echo "Checking Kubernetes configuration..."

if [ -f /root/.kube/config ]; then
    cp /root/.kube/config /tmp/config

    # Fix Windows paths
    sed -i 's|C:\\Users\\kisho\\.minikube|/root/.minikube|g' /tmp/config
    sed -i 's|\\|/|g' /tmp/config

    # Fix API server address
    sed -i 's|https://127.0.0.1:|https://host.docker.internal:|g' /tmp/config

    mv /tmp/config /root/.kube/config

    echo "Updated kubeconfig:"
    cat /root/.kube/config
fi

exec uvicorn backend.main:app --host 0.0.0.0 --port 8000