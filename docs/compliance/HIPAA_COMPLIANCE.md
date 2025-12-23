# HIPAA Compliance Testing Guidelines

## 1. Introduction
The Health Insurance Portability and Accountability Act (HIPAA) mandates strict protection of Protected Health Information (PHI). This document outlines how **EnterpriseQA-MasterFramework** ensures compliance during testing.

## 2. PII/PHI Redaction Policy
**CRITICAL**: Real patient data must **NEVER** be used in lower environments (Dev, Test, QA).

### Approved Test Data Sources
1.  **Synthetic Data**: Generated using `Faker` library capabilities in `framework/data_management/data_factory.py`.
2.  **Anonymized Production Data**: Prod data strictly processed through the **Data Anonymizer** tool (masking names, SSNs, DOBs).

## 3. Testing Requirements for HIPAA

### 3.1 Access Control Testing
- Verify **User Authentication** enforces strong passwords.
- Verify **Role-Based Access Control (RBAC)**:
    - Doctors can view patient records.
    - Receptionists can only view schedules.
    - Unauthorized users get `403 Forbidden`.

### 3.2 Audit Trails
- **Requirement**: Every access to PHI must be logged.
- **Test**: Perform an action (e.g., "View Record") and verify a corresponding entry exists in the `AUDIT_LOGS` table with:
    - Timestamp
    - User ID
    - Action Type
    - Record ID IP Address

### 3.3 Data Encryption
- **At Rest**: Verify DB columns for PHI are encrypted (e.g., AES-256).
- **In Transit**: Verify all API calls use HTTPS (TLS 1.2+).
    - *Automated Check*: `test_ssl_compliance.py` checks for valid certs and rejects HTTP.

## 4. Framework Compliance Features
- **Log Sanitation**: The `logger.py` utility is configured to automatically mask potential credit card numbers and SSNs before writing to disk.
- **Secure Configuration**: DB credentials are loaded from environment variables, never committed to Git.

## 5. Violation Incident Response
If PHI is detected in a test environment:
1.  **Stop Testing Immediately**.
2.  **Report** to Privacy Officer.
3.  **Purge** the data.
4.  **Investigate** how data leaked (e.g., flawed anonymization script).
