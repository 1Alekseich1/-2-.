#!/bin/sh
set -eu
test -s "${1:?Укажите путь к дампу}"
target="verify_$(date +%s)_$$"
docker compose exec -T db sh -ec 'createdb -U "$POSTGRES_USER" "$1"' sh "$target"
docker compose exec -T db sh -ec 'pg_restore --exit-on-error --no-owner -U "$POSTGRES_USER" -d "$1"' sh "$target" < "$1"
docker compose exec -T db sh -ec 'psql -v ON_ERROR_STOP=1 -U "$POSTGRES_USER" -d "$1" -c "SELECT version_num FROM alembic_version; SELECT count(*) AS books FROM books; SELECT role,count(*) FROM users GROUP BY role; SELECT count(*) AS loans FROM loans;"' sh "$target"
echo "Проверочная БД: $target"
