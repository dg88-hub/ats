"""
OWASP Zed Attack Proxy (ZAP) integration for security scanning.

This module provides integration with OWASP ZAP for automated
security vulnerability scanning of web applications.

Example:
    >>> from framework.security.owasp_scanner import OWASPScanner
    >>> scanner = OWASPScanner(api_key='your-api-key')
    >>> scanner.scan_url('https://example.com')
"""

import time
from typing import List, Dict, Any
from zapv2 import ZAPv2
from framework.utilities.logger import log


class OWASPScanner:
    """
    Security scanner using OWASP ZAP.
    
    Provides methods to run spidering and active scanning
    to identify security vulnerabilities.
    
    Attributes:
        zap (ZAPv2): ZAP API client
    """

    def __init__(self, proxy_address: str = 'http://localhost:8080', 
                 api_key: str = None):
        """
        Initialize OWASP scanner.
        
        Args:
            proxy_address: ZAP proxy address (default: http://localhost:8080)
            api_key: ZAP API key
        """
        self.zap = ZAPv2(proxies={'http': proxy_address, 'https': proxy_address}, 
                         apikey=api_key)
        self.api_key = api_key

    def scan_url(self, target_url: str) -> List[Dict[str, Any]]:
        """
        Run full security scan on target URL.
        
        Steps:
        1. Access URL (Spider)
        2. Wait for passive scan
        3. Run active scan
        
        Args:
            target_url: URL to scan
            
        Returns:
            List of alerts/vulnerabilities found
        """
        log.info(f"Starting security scan against {target_url}")
        
        # 1. Spider
        log.info(f"Spidering {target_url}...")
        scan_id = self.zap.spider.scan(target_url)
        self._wait_for_scan(self.zap.spider, scan_id, "Spider")
        
        # 2. Passive Scan (Automatic)
        time.sleep(5)  # Wait for passive scanner to catch up
        
        # 3. Active Scan
        log.info(f"Active scanning {target_url}...")
        scan_id = self.zap.ascan.scan(target_url)
        self._wait_for_scan(self.zap.ascan, scan_id, "Active Scan")
        
        # Report
        alerts = self.zap.core.alerts(baseurl=target_url)
        log.info(f"Scan complete. Found {len(alerts)} alerts.")
        return alerts

    def check_sql_injection_patterns(self, input_string: str) -> bool:
        """
        Check string for common SQL injection patterns (Static Analysis).
        
        Args:
            input_string: String to check
            
        Returns:
            True if potential injection detected
            
        Note: This is a basic static check, not a full ZAP scan.
        """
        patterns = [
            "' OR '1'='1",
            "; DROP TABLE", 
            "--",
            "UNION SELECT"
        ]
        return any(pattern.lower() in input_string.lower() for pattern in patterns)
        
    def _wait_for_scan(self, component, scan_id, name):
        """Helper to wait for ZAP scan completion."""
        while int(component.status(scan_id)) < 100:
            log.debug(f"{name} progress: {component.status(scan_id)}%")
            time.sleep(2)
        log.info(f"{name} completed")


__all__ = ['OWASPScanner']
