#!/bin/sh
set -e

DB_HOST=${DB_HOST:-auth-db}
DB_PORT=${DB_PORT:-5432}

echo "Waiting for auth-db $DB_HOST:$DB_PORT..."
until pg_isready -h $DB_HOST -p $DB_PORT; do
  echo "Database not ready, waiting..."
  sleep 2
done

echo "Waiting for auth-service migrations to complete..."
while ! curl -sf http://auth-service:8000/auth/health; do
  echo "Auth service not ready, waiting..."
  sleep 2
done

echo "Starting PDF service..."
exec "$@"