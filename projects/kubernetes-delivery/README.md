# Kubernetes delivery lab

Deploy a containerized HTTP service into a local kind cluster, validate readiness, simulate a failed rollout and recover.

```mermaid
flowchart LR
  Source --> Docker
  Docker --> Kind
  Kind --> Deployment
  Deployment --> Pods
  Service --> Pods
  SmokeTest --> Service
```

## Prerequisites
Docker, kind, kubectl, Bash and curl.

```sh
kind create cluster --name delivery
docker build -t demo-api:v1 .
kind load docker-image demo-api:v1 --name delivery
kubectl apply -f k8s.yaml
bash smoke.sh
```

## Failure and rollback
```sh
kubectl set image deployment/demo-api api=demo-api:missing
kubectl rollout status deployment/demo-api --timeout=30s
# Expected failure: image unavailable. Inspect before rollback.
kubectl get pods
kubectl describe deployment demo-api
kubectl rollout undo deployment/demo-api
bash smoke.sh
```

The rolling update keeps old ready replicas during a failed image rollout. PDB protects against voluntary disruptions, not node failure. Readiness here only checks the HTTP process; a real application should check critical dependencies. Local image loading avoids registry credentials; production should use immutable image digests, registry scanning, TLS ingress and external monitoring.

Cleanup: `kind delete cluster --name delivery`.
