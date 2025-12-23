# Architecture Decision Records (ADR)

## ADR-001: Adoption of Poetry
- **Status**: Accepted
- **Context**: `pip` and `requirements.txt` lack lock file capabilities and dependency resolution is often flaky.
- **Decision**: Use **Poetry** for dependency management.
- **Consequences**: Developers must learn basic poetry commands. CI/CD must install poetry.

## ADR-002: Pytest as Test Runner
- **Status**: Accepted
- **Context**: `unittest` is verbose and lacks fixtures.
- **Decision**: Use **Pytest**.
- **Consequences**: Powerful fixture management, vast plugin ecosystem.

## ADR-003: Hybrid Page Object Model
- **Status**: Accepted
- **Decision**: Use a strict POM structure in `framework/pages`.
- **Reasoning**: Enhances maintainability and separation of interactions from assertions.
