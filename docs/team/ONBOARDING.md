# QA Team Onboarding Guide

## Welcome to the Team! 🚀

This guide will help you set up your environment and contribute to the **EnterpriseQA-MasterFramework** within your first week.

## Day 1: Setup & Access
- [ ] **Access Grant**: Request access to GitHub, Jira, Confluence, and AWS/Azure.
- [ ] **Hardware**: Ensure you have a machine with 16GB+ RAM.
- [ ] **Software Installation**:
    - Python 3.10+
    - PyCharm Professional (License key in 1Password)
    - Docker Desktop
    - Git
- [ ] **Repository Setup**:
    ```bash
    git clone https://github.com/yourorg/enterpriseqa-framework.git
    cd enterpriseqa-masterframework
    make install
    ```

## Day 2: Understanding the Framework
- [ ] **Read Documentation**:
    - `README.md` (Project Overview)
    - `docs/test_strategy/TEST_STRATEGY.md` (How we test)
    - `docs/architecture/ARCHITECTURE.md` (System Design)
- [ ] **Code Walkthrough**:
    - Review `framework/pages/base_page.py` to understand UI interactions.
    - Review `tests/conftest.py` to understand fixtures.

## Day 3: First Contribution
- [ ] **Run Tests**: Execute `make test-smoke` and verify all pass locally.
- [ ] **Pick a Ticket**: Find a "Good First Issue" in Jira.
- [ ] **Create Branch**: `git checkout -b feature/YOUR-TICKET-ID-description`
- [ ] **Write Test**: Implement a simple test case.
- [ ] **Commit**: `git commit -m "feat: implemented login test"`
- [ ] **Pull Request**: Open a PR and tag two seniors for review.

## Day 4: Domain Knowledge
- [ ] **Shadowing**: Schedule 1 hour with a Senior SDET.
- [ ] **Business Logic**: Read the "Healthcare Patient Flow" wiki page.

## Day 5: Review & Feedback
- [ ] **First PR Merged**: Ensure your PR passes CI/CD and gets merged.
- [ ] **Feedback Session**: 1:1 with Manager to discuss the week.

## Coding Standards (Quick Reference)
- **Style**: PEP 8 (enforced by `black`).
- **Docstrings**: Required for all public methods (Google Style).
- **Type Hinting**: Mandatory for function arguments and return types.
