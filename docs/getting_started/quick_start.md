# Quick Start Guide

## Run Your First Test
Once installed, execute the smoke suite to verify setup:

```bash
make test-smoke
```

## IDE Setup (PyCharm)
1. Open `EnterpriseQA-MasterFramework` folder.
2. Go to **File > Settings > Project > Interpreter**.
3. Select "Add Local Interpreter" -> "Poetry Environment".
4. PyCharm should detect `pyproject.toml` automatically.

## Common Commands
| Action | Command |
|--------|---------|
| Run UI Tests | `make test-ui` |
| Run API Tests | `make test-api` |
| Generate Report | `make allure-report` |
