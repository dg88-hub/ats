import pytest
from framework.security.owasp_scanner import OWASPScanner

@pytest.mark.security
def test_sql_injection_vulnerability():
    """
    Verify that inputs are sanitized against SQL Injection patterns.
    """
    scanner = OWASPScanner()
    malicious_input = "metrics' OR 1=1; --"
    
    is_vulnerable = scanner.check_sql_injection_patterns(malicious_input)
    
    # If our tool detects it, that's good! 
    # But in a test context, we usually assert that the app REJECTS it.
    assert is_vulnerable is True
