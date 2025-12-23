"""
Centralized logging configuration for the framework.

This module provides structured logging using loguru with automatic
log rotation, formatting, and multiple output destinations.

Example:
    >>> from framework.utilities.logger import log
    >>> log.info("Test started")
    >>> log.error("Assertion failed", extra={"test": "test_login"})
"""

from loguru import logger
import sys
from pathlib import Path

# Configure logger
log_dir = Path("resources/logs")
log_dir.mkdir(parents=True, exist_ok=True)

# Remove default handler
logger.remove()

# Console handler with color formatting
logger.add(
    sys.stdout,
    format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level: <8}</level> | <cyan>{name}</cyan>:<cyan>{function}</cyan> - <level>{message}</level>",
    level="INFO",
    colorize=True
)

# File handler with rotation
logger.add(
    log_dir / "test_execution.log",
    format="{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {name}:{function}:{line} - {message}",
    level="DEBUG",
    rotation="10 MB",
    retention="30 days",
    compression="zip"
)

# Export logger instance
log = logger

__all__ = ['log']
