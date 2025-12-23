# Defect Management Process

## 1. Defect Life Cycle
Standard workflow for all bugs identified by QA.

1.  **New**: Defect logged by QA.
2.  **Triage/Open**: Reviewed by Product Owner/Dev Lead. Validated as a bug.
3.  **In Progress**: Developer working on a fix.
4.  **Ready for QA**: Fix deployed to QA environment.
5.  **Verified**: QA confirms fix passes regression.
6.  **Closed**: Defect resolved.

*Optional States:*
- **Deferred**: Valid bug but low priority; moved to backlog.
- **Rejected**: Not a bug (feature, duplicate, cannot reproduce).

## 2. Defect Reporting Template (Jira)

### Summary
[Component] Concise description of the error (e.g., "Patient Registration: 500 Error on submitting form with special characters")

### Description
**Environment**: QA / Staging / Prod
**Build Version**: v1.2.3
**Browser/OS**: Chrome 114 / Windows 11

**Pre-conditions**:
1. User is logged in as 'Admin'.

**Steps to Reproduce**:
1. Navigate to 'Add Patient'.
2. Enter valid details.
3. In 'Notes' field, enter string "$%^&*".
4. Click 'Save'.

**Expected Result**: System should save patient or display user-friendly error.

**Actual Result**: 500 Internal Server Error displayed.

**Attachments**:
- [Screenshot/Video]
- [Server Logs]
- [Network Trace (HAR file)]

## 3. Severity & Priority Definitions

| Severity (Impact) | Priority (Urgency) | SLA for Fix |
|-------------------|--------------------|-------------|
| **S1 (Blocker)** | **P1 (Immediate)** | 4 Hours |
| **S2 (Critical)** | **P1 (High)** | 24 Hours |
| **S3 (Major)** | **P2 (Medium)** | This Sprint |
| **S4 (Minor)** | **P3 (Low)** | Next Sprint |

## 4. Root Cause Analysis (RCA)
For all S1/S2 defects escaping to Production, a **5 Whys Analysis** meeting is mandatory to prevent recurrence.
