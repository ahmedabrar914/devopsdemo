# Database outage runbook

## Detect
Check API readiness, 5xx ratio, database logs and connection errors. Confirm whether liveness is still healthy.

## Diagnose
```sh
docker compose ps
docker compose logs --tail=100 db api
docker compose exec db pg_isready -U commerce
curl -i localhost:8080/readyz
```

Do not restart repeatedly or delete volumes. Check disk space and recent configuration changes before taking action.

## Recover
For the local outage drill, start the stopped database with docker compose start db. Wait for readiness and retrieve an existing order. Run integration tests to verify retry behavior. If data corruption is suspected, preserve evidence and validate a backup in an isolated database before considering restoration.

## Close
Record detection, mitigation and recovery timestamps. Calculate actual downtime and compare against objectives. Record root cause, customer impact, and follow-up actions. No measured recovery time is assumed.
