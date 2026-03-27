#!/bin/bash
set -euo pipefail

echo "========================================"
echo "  DevOps Agent Platform - Setup"
echo "========================================"

command -v docker >/dev/null 2>&1 || { echo "Docker is required but not installed. Aborting."; exit 1; }

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd "$SCRIPT_DIR/../.." && pwd)"

if [ ! -f "$PROJECT_ROOT/backend/.env" ]; then
    cp "$PROJECT_ROOT/backend/.env.example" "$PROJECT_ROOT/backend/.env"
    echo "Created backend/.env from .env.example"
fi

echo "Building and starting services..."
cd "$PROJECT_ROOT/infra/docker"
docker compose up -d --build

echo "Waiting for backend to be healthy..."
MAX_RETRIES=30
RETRY_COUNT=0
until curl -sf http://localhost:8000/health > /dev/null 2>&1; do
    RETRY_COUNT=$((RETRY_COUNT + 1))
    if [ $RETRY_COUNT -ge $MAX_RETRIES ]; then
        echo "Backend failed to start after $MAX_RETRIES attempts"
        docker compose logs backend
        exit 1
    fi
    echo "  Waiting... ($RETRY_COUNT/$MAX_RETRIES)"
    sleep 5
done

echo "Seeding database..."
docker compose exec backend python -m scripts.seed_db || echo "Seeding skipped"

echo ""
echo "========================================"
echo "  Setup Complete!"
echo "========================================"
echo "  Frontend:  http://localhost:3000"
echo "  Backend:   http://localhost:8000"
echo "  API Docs:  http://localhost:8000/docs"
echo "  Demo:      demo@devops.ai / demo1234"
echo "========================================"