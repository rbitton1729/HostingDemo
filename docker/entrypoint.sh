#!/usr/bin/env bash
set -e

python manage.py migrate --noinput
python manage.py collectstatic --noinput || true

exec gunicorn backenddemo.wsgi:application \
  --bind 0.0.0.0:8000 \
  --workers 3 \
  --threads 2
