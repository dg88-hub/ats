# Component Diagrams

```mermaid
graph TD
    Test[Test Scripts] --> Page[Page Objects]
    Page --> Driver[WebDriver Wrappers]
    Test --> API[API Clients]
    API --> Requests[Request Library]
    Test --> DB[DB Manager]
    DB --> SQLAlchemy
    Test --> Report[Allure/Slack]
```
