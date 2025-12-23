# Coding Standards

## Python
- **Style**: PEP 8.
- **Formatter**: Black.
- **Linter**: Flake8 / Pylint.
- **Type Hints**: Required for all function arguments.

## Selenium
- **Selectors**: Prefer ID > CSS > XPath.
- **Waits**: Use `WebDriverWait` (Explicit). NEVER use `time.sleep()`.

## API
- **Clients**: Use `BaseAPIClient` methods.
- **Validation**: Validate schema and status code.
