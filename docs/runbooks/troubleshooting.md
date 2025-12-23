# Troubleshooting Runbook

## 1. Environment Setup Issues

### "Poetry not found"
- **Symptom**: `make install` fails with `poetry: command not found`.
- **Fix**: Run `curl -sSL https://install.python-poetry.org | python3 -` and restart terminal.
- **Verification**: `poetry --version`.

### "ModuleNotFoundError: No module named 'framework'"
- **Symptom**: Running python script directly fails.
- **Fix**: Ensure you run via `poetry run python ...` or activate shell with `poetry shell`.
- **Root Cause**: PYTHONPATH not set for local script execution.

## 2. Test Execution Issues

### "WebDriverException: Message: 'chromedriver' executable needs to be in PATH"
- **Fix**: Run `poetry run webdriver-manager update`.
- **Workaround**: Check `.env` for `WEBDRIVER_PATH`.

### Flaky Tests
- **Symptom**: Test fails intermittently.
- **Action**: Mark with `@pytest.mark.flaky(reruns=3)` temporarily.
- **Root Cause**: Likely race condition or network latency. checking `wait_utils.py`.

## 3. Database Connection
- **Symptom**: `OperationalError: FATAL: password authentication failed`.
- **Fix**: Check `config/environments/dev.yaml` or `.env` file credentials.
