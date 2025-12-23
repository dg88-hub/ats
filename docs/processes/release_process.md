# Release Process

1.  **Code Freeze**: 2 days before release. No new `feat` merges to develop.
2.  **Regression Run**: Automated suite runs on Staging.
3.  **Sign-off**: QA Lead approves results in Jira.
4.  **Tagging**: Create git tag `v1.x.x`.
5.  **Deployment**: Pipeline deploys to Prod.
6.  **Smoke Test**: Run critical path tests on Prod.
