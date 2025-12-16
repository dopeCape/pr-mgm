#!/bin/bash

set -e

host="${DATABASE_HOST:-localhost}"
port="${DATABASE_PORT:-5432}"
user="${DATABASE_USER:-postgres}"

until PGPASSWORD=$DATABASE_PASSWORD psql -h "$host" -p "$port" -U "$user" -c '\q'; do
  echo "Postgres is unavailable - sleeping"
  sleep 1
done

echo "Postgres is up - continuing"

