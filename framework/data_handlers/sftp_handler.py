"""
SFTP file transfer handler for test automation.

This module provides utilities for transferring files via SFTP,
commonly needed for testing file upload/download scenarios.

Example:
    >>> from framework.data_handlers.sftp_handler import SFTPHandler
    >>> sftp = SFTPHandler('sftp.example.com', 'user', 'pass')
    >>> sftp.upload_file('local.txt', '/remote/path/file.txt')
"""

import paramiko
from typing import Optional
from pathlib import Path
from framework.utilities.logger import log


class SFTPHandler:
    """
    SFTP file transfer handler using paramiko.
    
    Provides methods for uploading and downloading files via SFTP,
    useful for testing file transfer workflows.
    
    Attributes:
        hostname (str): SFTP server hostname
        port (int): SFTP server port
        username (str): Authentication username
    """

    def __init__(self, hostname: str, username: str, password: str = None,
                 private_key_path: str = None, port: int = 22):
        """
        Initialize SFTP handler.
        
        Args:
            hostname: SFTP server hostname
            username: Authentication username
            password: Authentication password (if using password auth)
            private_key_path: Path to private key (if using key auth)
            port: SFTP port (default: 22)
        """
        self.hostname = hostname
        self.port = port
        self.username = username
        self.password = password
        self.private_key_path = private_key_path
        self.client = None
        self.sftp = None

    def connect(self) -> None:
        """
        Establish SFTP connection.
        
        Raises:
            Exception: If connection fails
            
        Example:
            >>> handler = SFTPHandler('sftp.test.com', 'user', 'pass')
            >>> handler.connect()
        """
        log.info(f"Connecting to SFTP server: {self.hostname}:{self.port}")
        
        self.client = paramiko.SSHClient()
        self.client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        
        try:
            if self.private_key_path:
                # Key-based authentication
                private_key = paramiko.RSAKey.from_private_key_file(self.private_key_path)
                self.client.connect(
                    hostname=self.hostname,
                    port=self.port,
                    username=self.username,
                    pkey=private_key
                )
            else:
                # Password authentication
                self.client.connect(
                    hostname=self.hostname,
                    port=self.port,
                    username=self.username,
                    password=self.password
                )
            
            self.sftp = self.client.open_sftp()
            log.info("SFTP connection established")
            
        except Exception as e:
            log.error(f"SFTP connection failed: {e}")
            raise

    def upload_file(self, local_path: str, remote_path: str) -> None:
        """
        Upload file to SFTP server.
        
        Args:
            local_path: Path to local file
            remote_path: Destination path on server
            
        Example:
            >>> handler.upload_file('data.csv', '/uploads/data.csv')
        """
        if not self.sftp:
            self.connect()
        
        log.info(f"Uploading {local_path} to {remote_path}")
        self.sftp.put(local_path, remote_path)
        log.info("Upload complete")

    def download_file(self, remote_path: str, local_path: str) -> None:
        """
        Download file from SFTP server.
        
        Args:
            remote_path: Path to file on server
            local_path: Destination path locally
        """
        if not self.sftp:
            self.connect()
        
        log.info(f"Downloading {remote_path} to {local_path}")
        self.sftp.get(remote_path, local_path)
        log.info("Download complete")

    def list_files(self, remote_path: str = '.') -> list:
        """
        List files in remote directory.
        
        Args:
            remote_path: Remote directory path
            
        Returns:
            List of filenames
        """
        if not self.sftp:
            self.connect()
        
        return self.sftp.listdir(remote_path)

    def disconnect(self) -> None:
        """Close SFTP connection."""
        if self.sftp:
            self.sftp.close()
        if self.client:
            self.client.close()
        log.info("SFTP connection closed")

    def __enter__(self):
        """Context manager entry."""
        self.connect()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit."""
        self.disconnect()


__all__ = ['SFTPHandler']
