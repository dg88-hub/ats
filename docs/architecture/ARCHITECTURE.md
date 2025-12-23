# System Architecture

## Overview
The **EnterpriseQA-MasterFramework** follows a layered architecture design to ensure separation of concerns, scalability, and maintainability.

```mermaid
graph TD
    TestLayer[Tests Layer (Pytest)] --> PageLayer[Page Object / API Layer]
    PageLayer --> CoreLayer[Core Framework Layer]
    CoreLayer --> DriverLayer[WebDriver / HTTP Libs]
    CoreLayer --> UtilsLayer[Utilities (Log, Config, DB)]
    TestLayer --> Reporting[Reporting Engine (Allure)]
```

## Layers

### 1. Test Layer
- Contains test scripts (`tests/`).
- Uses `pytest` fixtures for setup/teardown.
- Focuses on business logic assertions.

### 2. Abstraction Layer
- **UI**: Page Object Model (`framework/pages`). Encapsulates page elements and behaviors.
- **API**: API Clients (`framework/api_client`). Encapsulates endpoints and request structure.

### 3. Core Framework
- Base classes (`BasePage`, `BaseTest`).
- Driver management.
- Configuration loading.

### 4. Utilities
- Logging, Database connectors, Data generators (Faker).

## Design Decisions
- **Poetry**: Used for deterministic dependency management (lock files).
- **Pytest**: Chosen for its powerful fixture system and ecosystem.
- **Allure**: Selected for executive-level reporting capabilities.
