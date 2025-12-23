# Contributing to EnterpriseQA-MasterFramework

Thank you for your interest in contributing! This document provides guidelines and best practices.

## 📋 Table of Contents

- [Getting Started](#getting-started)
- [Development Workflow](#development-workflow)
- [Coding Standards](#coding-standards)
- [Testing Requirements](#testing-requirements)
- [Pull Request Process](#pull-request-process)
- [Code Review Guidelines](#code-review-guidelines)

## Getting Started

1. **Fork the repository**
2. **Clone your fork**:
   ```bash
   git clone https://github.com/YOUR_USERNAME/enterpriseqa-framework.git
   cd enterpriseqa-framework
   ```
3. **Set up development environment**:
   ```bash
   make install
   poetry shell
   ```
4. **Create a feature branch**:
   ```bash
   git checkout -b feature/your-feature-name
   ```

## Development Workflow

We follow **GitFlow** branching strategy:

- `main`: Production-ready code
- `develop`: Integration branch for features
- `feature/*`: New features
- `bugfix/*`: Bug fixes
- `hotfix/*`: Emergency production fixes

### Branch Naming Convention

- Feature: `feature/add-login-page`
- Bugfix: `bugfix/fix-timeout-issue`
- Hotfix: `hotfix/critical-security-patch`

## Coding Standards

### Python Style Guide

- **PEP 8** compliance (enforced by `black` and `flake8`)
- **Type hints** for all function parameters and returns
- **Docstrings** for all public modules, classes, and functions (Google style)
- **Maximum line length**: 100 characters

### Example

```python
def calculate_pass_rate(passed: int, total: int) -> float:
    """
    Calculate test pass rate percentage.
    
    Args:
        passed: Number of passed tests
        total: Total number of tests
        
    Returns:
        Pass rate as percentage (0-100)
        
    Example:
        >>> calculate_pass_rate(45, 50)
        90.0
    """
    if total == 0:
        return 0.0
    return (passed / total) * 100
```

### Code Formatting

Run before committing:

```bash
make format  # Auto-format with black
make lint    # Check with pylint and flake8
```

## Testing Requirements

All contributions **must** include tests:

### For New Features

- Unit tests for core logic
- Integration tests for API/UI interactions
- At least **80% code coverage**

### For Bug Fixes

- Regression test reproducing the bug
- Proof that fix resolves the issue

### Running Tests

```bash
# Run your new tests
poetry run pytest tests/your_new_test.py -v

# Check coverage
poetry run pytest --cov=framework --cov-report=html
```

## Pull Request Process

1. **Update documentation** if adding features
2. **Add tests** with 80%+ coverage
3. **Run full test suite**:
   ```bash
   make test
   make lint
   ```
4. **Update CHANGELOG.md** with your changes
5. **Create Pull Request** with this template:

```markdown
## Description
Brief description of changes

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Breaking change
- [ ] Documentation update

## Testing
- [ ] Unit tests added
- [ ] Integration tests added
- [ ] All tests pass locally
- [ ] Code coverage ≥ 80%

## Checklist
- [ ] Code follows style guidelines
- [ ] Self-review completed
- [ ] Documentation updated
- [ ] No new warnings
```

6. **Request review** from at least 2 team members

## Code Review Guidelines

### For Reviewers

- ✅ Check for proper test coverage
- ✅ Verify code follows standards
- ✅ Look for potential bugs or edge cases
- ✅ Ensure documentation is clear
- ✅ Validate that CI/CD passes

### For Contributors

- Respond to feedback within 48 hours
- Make requested changes in new commits
- Don't force-push after review starts
- Squash commits before merge

## Commit Message Format

Follow **Conventional Commits**:

```
<type>(<scope>): <subject>

<body>

<footer>
```

**Types**:
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `style`: Code style changes (formatting)
- `refactor`: Code refactoring
- `test`: Adding tests
- `chore`: Maintenance tasks

**Examples**:

```
feat(api): add GraphQL client support

- Implemented GraphQLClient class
- Added query/mutation helpers
- Included comprehensive tests

Closes #123
```

```
fix(ui): resolve timeout in checkout flow

Updated explicit wait from 10s to 30s for payment processing
```

## Questions?

- **Slack**: #qa-automation channel
- **Email**: qa-lead@example.com
- **GitHub Discussions**: Ask questions about contributing

Thank you for contributing! 🙏
