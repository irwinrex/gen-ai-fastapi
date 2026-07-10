#!/usr/bin/env bash
set -euo pipefail

# Usage: ./deploy.sh <ec2-host> [docker-image-tag]
# Example: ./deploy.sh ec2-54-123-45-67.compute-1.amazonaws.com myuser/gen-ai-fastapi:latest

HOST="${1:?Usage: $0 <ec2-host> [image-tag]}"
TAG="${2:-gen-ai-fastapi:latest}"

echo "==> Building Docker image..."
docker build -t "$TAG" .

echo "==> Saving image to tarball..."
docker save "$TAG" | gzip > /tmp/gen-ai-fastapi.tar.gz

echo "==> Copying image and compose file to EC2..."
scp /tmp/gen-ai-fastapi.tar.gz docker-compose.yml .env "ubuntu@$HOST:~/"

echo "==> Loading image and starting on EC2..."
ssh "ubuntu@$HOST" << 'SSH'
  sudo mkdir -p /app/data
  docker load < ~/gen-ai-fastapi.tar.gz
  docker compose -f ~/docker-compose.yml --env-file ~/.env up -d
  docker image prune -f
SSH

rm /tmp/gen-ai-fastapi.tar.gz
echo "==> Done! API is running at http://$HOST:8000"
