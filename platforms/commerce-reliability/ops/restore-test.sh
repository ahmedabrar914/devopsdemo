#!/usr/bin/env bash
set -euo pipefail
dump="${1:-commerce.dump}"
sha256sum -c "$dump.sha256"
name="restore_test_$(date +%s)_$$"
docker compose exec -T db createdb -U commerce "$name"
trap 'docker compose exec -T db dropdb -U commerce "$name"' EXIT
docker compose exec -T db pg_restore --exit-on-error -U commerce -d "$name" < "$dump"
docker compose exec -T db psql -v ON_ERROR_STOP=1 -U commerce -d "$name" -c 'SELECT count(*) FROM orders;'
