#!/bin/sh
set -e

DB_HOST=${DB_HOST:-auth-db}
DB_PORT=${DB_PORT:-5432}

echo "Waiting for database $DB_HOST:$DB_PORT..."
while ! nc -z $DB_HOST $DB_PORT; do
  echo "Database not ready, waiting..."
  sleep 1
done

echo "Database is up. Running Alembic migrations..."
alembic upgrade head || { echo "Alembic migrations failed"; exit 1; }

echo "Migrations done. Starting FastAPI..."
exec uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload