#!/usr/bin/env bash
set -e

# Wait for the database to accept connections before migrating.
if [ -n "${POSTGRES_HOST}" ]; then
  echo "Waiting for Postgres at ${POSTGRES_HOST}:${POSTGRES_PORT:-5432}..."
  until python -c "import socket,os,sys; s=socket.socket(); s.settimeout(2)
try:
    s.connect((os.environ['POSTGRES_HOST'], int(os.environ.get('POSTGRES_PORT','5432')))); s.close()
except Exception:
    sys.exit(1)" 2>/dev/null; do
    sleep 1
  done
  echo "Postgres is up."
fi

python manage.py migrate --noinput
python manage.py collectstatic --noinput || true

exec "$@"
