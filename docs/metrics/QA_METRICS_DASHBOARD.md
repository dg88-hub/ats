# QA Metrics Dashboard Strategy

## 1. Key Performance Indicators (KPIs)

### Quality Metrics
- **Defect Leakage Rate**: `(Defects in Prod / Total Defects) * 100`. Goal: < 2%.
- **Defect Density**: Defects per 1000 lines of code (KLOC).
- **Test Pass Rate**: First-pass yield of regression suite. Goal: > 95%.

### Velocity Metrics
- **Automation Coverage**: `%` of manual test cases automated. Goal: > 80%.
- **Execution Time**: Total time for full regression cycle. Goal: < 1 hour.
- **Mean Time To Detect (MTTD)**: Avg time from code commit to defect detection.

## 2. Dashboard Panels (Grafana)

### Row 1: Health Overview
- **Build Status**: Green/Red indicator.
- **Release Readiness**: Score based on open P1/P2 bugs.

### Row 2: Automation ROI
- **Hours Saved**: `(Manual Execution Time - Auto Execution Time) * Runs`.
- **Resource Utilization**: Grid node usage efficiency.

## 3. Data Sources
- **Allure**: For pass/fail counts.
- **Jira**: For bug counts and severity.
- **Jenkins/GitHub**: For pipeline duration.
