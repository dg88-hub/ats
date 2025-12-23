.PHONY: install test lint format coverage clean help

help:
	@echo "Available commands:"
	@echo "  make install        - Install dependencies using poetry"
	@echo "  make test           - Run all tests"
	@echo "  make test-smoke     - Run smoke tests"
	@echo "  make test-ui        - Run UI tests"
	@echo "  make test-api       - Run API tests"
	@echo "  make lint           - Run linting checks (pylint, flake8, mypy)"
	@echo "  make format         - Format code (black, isort)"
	@echo "  make coverage       - Run tests with coverage report"
	@echo "  make security-scan  - Run security checks"
	@echo "  make allure-report  - Generate and serve Allure report"
	@echo "  make docker-build   - Build Docker image"
	@echo "  make clean          - Clean up cache and build artifacts"

install:
	poetry install

test:
	poetry run pytest tests/

test-smoke:
	poetry run pytest tests/ -m smoke

test-ui:
	poetry run pytest tests/ui/ -v

test-api:
	poetry run pytest tests/api/ -v

lint:
	poetry run pylint framework tests
	poetry run flake8 framework tests
	poetry run mypy framework tests

format:
	poetry run black framework tests
	poetry run isort framework tests

coverage:
	poetry run pytest --cov=framework --cov-report=html

security-scan:
	poetry run bandit -r framework
	poetry run safety check

allure-report:
	allure generate resources/reports/allure-results --clean -o resources/reports/allure-report
	allure open resources/reports/allure-report

docker-build:
	docker build -t enterpriseqa-framework:latest -f docker/Dockerfile .

docker-run:
	docker-compose -f docker/docker-compose.yml up

clean:
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	rm -rf .pytest_cache .coverage htmlcov resources/reports/*
