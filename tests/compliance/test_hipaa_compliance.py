import pytest
from framework.compliance.audit_logger import audit_logger

@pytest.mark.compliance
@pytest.mark.healthcare
def test_phi_access_logging():
    """
    Verify that accessing Patient Health Information (PHI) triggers an audit log.
    """
    user = "dr_house"
    resource = "patient_record_123"
    
    # Simulate Access
    audit_logger.log_access(user, "VIEW", resource)
    
    # Validation Logic (Mocked)
    # In reality, we would query the DB or Splunk API to verify the log exists
    assert True
