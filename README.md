# EnterpriseQA-MasterFramework

> **Enterprise-grade QA Automation Framework** for Healthcare, Banking, and Telecom domains.  
> Designed for scalability, reliability, and compliance (HIPAA, PCI-DSS, SOC2).

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)

---

## 🚀 Features

- **Hybrid Framework**: Supports UI (Selenium/Playwright), API (REST/GraphQL/SOAP), and Database testing
- **Dependency Management**: Powered by **Poetry** (Maven equivalent for Python)
- **Page Object Model (POM)**: Robust and maintainable UI interaction pattern
- **Reporting**: Integrated **Allure** reporting with screenshots and logs
- **CI/CD Ready**: Dockerized execution and GitHub Actions workflows
- **Compliance**: Built-in PII redaction, audit logging, and HIPAA validation
- **PyCharm Integrated**: Pre-configured run configurations and project settings
- **Comprehensive Coverage**: Security (OWASP), Accessibility (WCAG), Performance (Locust)

---

## 🛠️ Quick Start

### Prerequisites
- **Python 3.10+** ([Download](https://www.python.org/downloads/))
- **Poetry** for dependency management: `pip install poetry`
- **Docker** (optional, for containerized execution)
- **Chrome/Firefox** browsers for UI testing

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/yourorg/enterpriseqa-framework.git
   cd EnterpriseQA-MasterFramework
   ```

2. **Install dependencies:**
   ```bash
   make install
   # OR
   poetry install
   ```

3. **Activate virtual environment:**
   ```bash
   poetry shell
   ```

4. **Verify installation:**
   ```bash
   make test-smoke
   ```

---

## 🏃 Running Tests

The framework includes a comprehensive `Makefile` for common operations:

| Command | Description |
|---------|-------------|
| `make test` | Run all tests |
| `make test-smoke` | Run smoke tests only (~5 min) |
| `make test-ui` | Run UI tests |
| `make test-api` | Run API tests |
| `make test-security` | Run security tests (OWASP) |
| `make test-compliance` | Run HIPAA compliance tests |
| `make lint` | Run code linters (black, pylint, mypy) |
| `make format` | Auto-format code with black |
| `make allure-report` | Generate and view Allure report |

### Running Specific Test Markers

```bash
# Run only healthcare domain tests
poetry run pytest -m healthcare

# Run critical path tests
poetry run pytest -m "smoke or critical"

# Run tests with parallel execution (8 workers)
poetry run pytest -n=8 tests/
```

### PyCharm Setup

This project contains a pre-configured `.idea/` folder:

1. **Open in PyCharm**: `File > Open` → Select `EnterpriseQA-MasterFramework` folder
2. **Run Configurations**: Available in dropdown (Run Smoke Tests, Run UI Tests, etc.)
3. **Python Interpreter**: PyCharm should auto-detect Poetry environment

---

## 📁 Project Structure

```
EnterpriseQA-MasterFramework/
├── config/                    # Configuration files
│   ├── environments/          # Per-environment configs (dev, qa, prod)
│   ├── api/                   # API endpoint mappings
│   ├── database/              # DB connection configs
│   └── test_data/             # Test user credentials
├── docs/                      # Comprehensive documentation
│   ├── getting_started/       # Installation, quick start
│   ├── architecture/          # Design decisions (ADRs)
│   ├── test_strategy/         # Test strategy & risk matrix
│   ├── user_guides/           # How to write tests
│   ├── team/                  # Onboarding, contributing
│   └── compliance/            # HIPAA, PCI-DSS requirements
├── framework/                 # Core framework code
│   ├── pages/                 # Page Object Models (Healthcare, Banking)
│   ├── api_client/            # REST, GraphQL, SOAP clients
│   ├── database/              # DB utilities (Oracle, Postgres, MongoDB)
│   ├── data_handlers/         # Excel, CSV, JSON, SFTP handlers
│   ├── data_management/       # Data factory (Faker integration)
│   ├── security/              # OWASP scanner, security tests
│   ├── accessibility/         # WCAG validator (Axe-core)
│   ├── compliance/            # Audit logger, HIPAA validation
│   ├── reporting/             # Slack notifier, Allure integration
│   ├── performance/           # Locust scenarios
│   ├── chaos/                 # Fault injection for resilience
│   ├── ci_cd/                 # Test selector, parallel executor
│   └── utilities/             # Logger, config loader, retry logic
├── tests/                     # Test suites
│   ├── ui/                    # Selenium UI tests
│   ├── api/                   # REST/GraphQL API tests
│   ├── database/              # Database integrity tests
│   ├── etl/                   # Data pipeline tests
│   ├── performance/           # Load tests (Locust)
│   ├── security/              # Security vulnerability tests
│   ├── accessibility/         # WCAG compliance tests
│   ├── compliance/            # HIPAA audit tests
│   ├── e2e/                   # End-to-end user journeys
│   └── resilience/            # Chaos engineering tests
├── resources/                 # Test resources
│   ├── test_data/             # CSV, JSON, Excel test data
│   ├── mock_data/             # API response mocks
│   └── reports/               # Generated test reports
├── scripts/                   # Utility scripts
│   ├── setup/                 # Environment setup
│   ├── data/                  # Test data generation
│   ├── ci_cd/                 # CI/CD runners
│   └── reporting/             # Report generators
├── docker/                    # Docker & Kubernetes configs
│   ├── Dockerfile             # Test runner container
│   ├── docker-compose.yml     # Multi-service setup
│   └── k8s/                   # Kubernetes manifests
└── monitoring/                # Grafana & Prometheus configs
    ├── grafana/               # QA metrics dashboards
    └── prometheus/            # Metrics collection
```

---

## 🧪 Writing Your First Test

### UI Test Example

```python
# tests/ui/test_login.py
import pytest
from framework.pages.banking.login_page import BankingLoginPage

@pytest.mark.ui
def test_valid_login(driver):
    page = BankingLoginPage(driver)
    page.login("testuser", "password123")
    assert page.is_login_successful()
```

### API Test Example

```python
# tests/api/test_users.py
import pytest

@pytest.mark.api
def test_get_user(api_client):
    response = api_client.get("/users/1")
    api_client.assert_status_code(response, 200)
    assert response.json()['id'] == 1
```

---

## 🔧 Configuration

### Environment Variables

Create a `.env` file in the project root:

```env
ENV=qa
BASE_URL=https://qa.example.com
API_URL=https://api-qa.example.com
DB_HOST=qa-db.example.com
DB_USER=qa_user
SLACK_BOT_TOKEN=xoxb-your-token-here
```

### Environment-Specific Configs

Edit `config/environments/{env}.yaml`:

```yaml
environment: qa
base_url: "https://qa.healthcare.example.com"
timeouts:
  implicit: 10
  explicit: 30
```

---

## 📊 Reporting

### Allure Reports

Generate rich HTML reports with test history, trends, and screenshots:

```bash
make allure-report
```

### Slack Notifications

Configure Slack integration for real-time test results:

```python
from framework.reporting.slack_notifier import slack_notifier

slack_notifier.send_test_summary(passed=45, failed=2, skipped=1)
```

---

## 🚢 CI/CD Integration

### GitHub Actions

Workflows are pre-configured in `.github/workflows/`:

- **ci-smoke-tests.yml**: Runs on every PR (~5 minutes)
- **ci-regression.yml**: Nightly full regression
- **ci-security-scan.yml**: Security vulnerability scanning
- **cd-staging-deploy.yml**: Deploy tests to staging
- **test-flakiness-detector.yml**: Identify unstable tests

### Docker Execution

```bash
# Build container
make docker-build

# Run tests in container
docker-compose up
```

---

## 👨‍💻 Contributing

Please refer to [`docs/team/CONTRIBUTING.md`](docs/team/CONTRIBUTING.md) for detailed guidelines on:

- Branching strategy (GitFlow)
- Commit message format (Conventional Commits)
- Code review checklist
- Testing requirements

---

## 📚 Documentation

- **[Getting Started Guide](docs/getting_started/quick_start.md)**: Installation and first test
- **[Architecture Overview](docs/architecture/ARCHITECTURE.md)**: Framework design
- **[Test Strategy](docs/test_strategy/TEST_STRATEGY.md)**: Testing approach and pyramid
- **[User Guide](docs/user_guides/USER_GUIDE.md)**: Writing and debugging tests
- **[HIPAA Compliance](docs/compliance/HIPAA_COMPLIANCE.md)**: Healthcare testing requirements
- **[Troubleshooting](docs/runbooks/troubleshooting.md)**: Common issues and solutions

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- Built for Lead QA/SDET professionals
- Supports Healthcare (HIPAA), Banking (PCI-DSS), and Oracle EBS domains
- Designed for enterprise-scale test automation

---

## 📧 Contact

- **Lead QA**: qa-lead@example.com
- **Issues**: [GitHub Issues](https://github.com/yourorg/enterpriseqa-framework/issues)
- **Documentation**: [Wiki](https://github.com/yourorg/enterpriseqa-framework/wiki)
