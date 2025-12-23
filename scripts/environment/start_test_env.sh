#!/bin/bash
echo "Starting Test Environment..."
docker-compose -f docker/docker-compose.yml up -d
echo "Environment started successfully!"
