# Commerce reliability platform

A production-inspired order-processing platform with transactional persistence, retry-safe writes, telemetry, backup verification and automated failure drills. This is a local integration environment, not a deployed production service.

```mermaid
flowchart LR
 Client --> API[Order API / Gunicorn]
 API --> DB[(PostgreSQL)]
 Prometheus --> API
 Grafana --> Prometheus
 DB --> Backup[Verified backup]
 Backup --> Restore[Isolated restore test]
 CI --> API
 CI --> Restore
```

## Quick start
Docker Compose v2, curl, Python 3 and Bash. Create a local .env with DB_PASSWORD and GRAFANA_PASSWORD set to unique URL-safe passwords. Never commit it.
```sh
docker compose up -d --build
curl -f localhost:8080/readyz
curl -X POST localhost:8080/orders -H 'Content-Type: application/json' -H 'Idempotency-Key: demo-001' -d '{"sku":"book","quantity":2}'
python tests/integration.py
bash ops/backup.sh
bash ops/restore-test.sh
```
Prometheus: localhost:9090. Grafana: localhost:3000 (admin and configured password).
Dashboard queries: sum(rate(flask_http_request_total[5m])); histogram_quantile(0.95,sum by(le)(rate(flask_http_request_duration_seconds_bucket[5m]))); up{job="commerce"}.

## Reliability objectives
Proposed targets: 99.9% successful eligible requests over 30 days, p95 latency below 300ms, RPO 15 minutes, RTO 30 minutes. These are design targets, not measured results. Exclude client errors and health/metrics endpoints when calculating customer-facing SLOs. Current alert rules are coarse operational signals, not full SLO burn-rate alerts.

## Failure drill
Stop db using docker compose stop db. Readiness should return 503 while liveness remains healthy. Restart db and verify readiness and order retrieval. Repeat an order with the same idempotency key; the database unique constraint prevents duplicate writes. A changed payload with the same key returns 409.

## Recovery
Backup script creates a custom-format PostgreSQL dump and checksum. Restore test checks integrity and restores into a temporary database without overwriting the primary. Row count is a basic check; production recovery requires application-level reconciliation and measured RTO/RPO. Store backups encrypted off-host and schedule them independently.

## Production gaps
Single database and single API replica in this local stack. No payment integration, authentication, inventory service, TLS ingress, alert notification routing, cloud provisioning or production load test. For deployment, use managed multi-AZ PostgreSQL, Kubernetes replicas, external secrets, network policies, image signing and progressive delivery. No real customer data.

Cleanup: docker compose down (preserves data); docker compose down -v destroys local data.
