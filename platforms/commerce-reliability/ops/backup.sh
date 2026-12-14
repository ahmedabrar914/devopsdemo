#!/usr/bin/env bash
set -euo pipefail
umask 077
out="${1:-commerce.dump}"
tmp=$(mktemp "${out}.XXXXXX")
trap 'rm -f "$tmp"' EXIT
docker compose exec -T db pg_dump -U commerce -Fc commerce > "$tmp"
docker compose exec -T db pg_restore --list < "$tmp" >/dev/null
mv "$tmp" "$out"
sha256sum "$out" > "$out.sha256"
