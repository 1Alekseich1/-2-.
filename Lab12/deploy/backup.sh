#!/bin/sh
set -eu
umask 077
mkdir -p backups
file="backups/booknest-$(date -u +%Y%m%d-%H%M%S).dump"
docker compose exec -T db sh -ec 'pg_dump -U "$POSTGRES_USER" -d "$POSTGRES_DB" -Fc' > "$file.partial"
docker compose exec -T db pg_restore --list < "$file.partial" >/dev/null
mv "$file.partial" "$file"
printf '%s\n' "$file"
