#!/usr/bin/env bash
set -euo pipefail
kubectl rollout status deployment/demo-api --timeout=120s
kubectl port-forward service/demo-api 18080:80 >/tmp/demo-api-forward.log 2>&1 &
pid=$!
trap 'kill "$pid" 2>/dev/null || true' EXIT
for i in $(seq 1 30); do
  if curl -fsS --max-time 2 http://127.0.0.1:18080/readyz; then
    exit 0
  fi
  sleep 1
done
cat /tmp/demo-api-forward.log
exit 1
