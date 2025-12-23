#!/bin/bash
echo "Running Smoke Tests..."
poetry run pytest tests/ -m smoke --junitxml=reports/smoke.xml
