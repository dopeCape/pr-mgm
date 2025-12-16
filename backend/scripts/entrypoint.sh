#!/bin/bash

set -e

echo "Waiting for PostgreSQL..."
/app/scripts/wait-for-db.sh

echo "Running migrations..."
python manage.py makemigrations --noinput
python manage.py migrate --noinput

echo "Collecting static files..."
python manage.py collectstatic --noinput || true

echo "Starting application..."
exec "$@"

