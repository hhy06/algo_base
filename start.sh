#!/bin/bash
set -e

# Create log directory if not exists
mkdir -p logs

echo "Starting algo_service with gunicorn..."
exec gunicorn \
    --config gunicorn.conf.py \
    "main:create_app()"
