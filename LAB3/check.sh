#!/bin/sh
set -eu
cd "$(dirname "$0")"
if docker compose version >/dev/null 2>&1; then
  dc(){ docker compose "$@"; }
else
  dc(){ docker-compose "$@"; }
fi
if [ ! -f .env ]; then
  (umask 077
   echo "DJANGO_SECRET_KEY=$(openssl rand -hex 36)" > .env
   echo "POSTGRES_PASSWORD=$(openssl rand -hex 24)" >> .env)
fi
dc up -d --wait --wait-timeout 160
dc exec -T web python manage.py test myapp -v 2
curl -fsS "http://127.0.0.1:8000${CHECK_PATH:-/myapp/}" | grep -q 'Производственные задания'
grep -q 'GET /myapp/' logs/requests.log
echo 'PASS: PostgreSQL, Django, HTTP, requests.log'
