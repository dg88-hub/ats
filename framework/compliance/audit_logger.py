"""
HIPAA Compliance Audit Logging.

This module provides specialized logging for PHI (Protected Health Information)
access, ensuring immutable audit trails required by HIPAA regulations.

Example:
    >>> from framework.compliance.audit_logger import audit_logger
    >>> audit_logger.log_access("dr_house", "VIEW", "patient_123")
"""

import json
import hashlib
from datetime import datetime
from pathlib import Path
from typing import Dict, Any, Optional
from framework.utilities.logger import log


class AuditLogger:
    """
    Secure audit logger for compliance tracking.
    
    Logs all access to sensitive data with cryptographic checksums
    to prevent tampering.
    """

    def __init__(self, log_path: str = "resources/logs/audit.log"):
        """
        Initialize audit logger.
        
        Args:
            log_path: Path to audit log file
        """
        self.log_path = Path(log_path)
        self.log_path.parent.mkdir(parents=True, exist_ok=True)

    def log_access(self, user_id: str, action: str, resource_id: str, 
                  details: Optional[Dict] = None) -> str:
        """
        Log access to sensitive resource.
        
        Args:
            user_id: ID of user accessing data
            action: Action performed (VIEW, EDIT, DELETE)
            resource_id: ID of resource accessed
            details: Optional extra details
            
        Returns:
            Log entry ID (hash)
        """
        timestamp = datetime.utcnow().isoformat()
        
        entry = {
            "timestamp": timestamp,
            "user_id": user_id,
            "action": action,
            "resource_id": resource_id,
            "details": details or {}
        }
        
        # Create hash of the entry for integrity
        entry_str = json.dumps(entry, sort_keys=True)
        entry_hash = hashlib.sha256(entry_str.encode()).hexdigest()
        
        final_log = {
            "id": entry_hash,
            "data": entry
        }
        
        with open(self.log_path, 'a') as f:
            f.write(json.dumps(final_log) + "\n")
            
        log.info(f"AUDIT LOG: User {user_id} performed {action} on {resource_id} [Hash: {entry_hash[:8]}]")
        
        return entry_hash

    def verify_integrity(self) -> bool:
        """
        Verify integrity of audit logs.
        
        Checks that all log entries match their hashes.
        
        Returns:
            True if all logs are valid
        """
        if not self.log_path.exists():
            return True
            
        try:
            with open(self.log_path, 'r') as f:
                for line in f:
                    record = json.loads(line)
                    stored_hash = record['id']
                    data = record['data']
                    
                    calculated_hash = hashlib.sha256(
                        json.dumps(data, sort_keys=True).encode()
                    ).hexdigest()
                    
                    if stored_hash != calculated_hash:
                        log.error(f"Audit Log Integrity Failure! Record: {stored_hash}")
                        return False
            
            log.info("Audit log integrity verified successfully")
            return True
            
        except Exception as e:
            log.error(f"Failed to verify audit logs: {e}")
            return False


# Global instance
audit_logger = AuditLogger()

__all__ = ['AuditLogger', 'audit_logger']
