"""
Base test class providing common test utilities and fixtures.

This module provides a foundation for all test classes, offering
shared setup/teardown logic and utility methods.

Example:
    >>> class TestLogin(BaseTest):
    ...     def test_valid_login(self):
    ...         # Test implementation
    ...         pass
"""

import pytest
from framework.utilities.logger import log
from framework.core.test_context import TestContext


class BaseTest:
    """
    Base class for all test classes in the framework.
    
    Provides common setup/teardown logic, test context management,
    and utility methods for all tests.
    
    Attributes:
        test_name (str): Name of current test
        context (TestContext): Shared test context
    """

    @pytest.fixture(autouse=True)
    def setup_teardown(self, request):
        """
        Automatic setup and teardown for all tests.
        
        This fixture runs before and after every test method,
        providing consistent initialization and cleanup.
        
        Args:
            request: Pytest request object containing test info
        """
        # Setup
        self.test_name = request.node.name
        log.info(f"=== Starting Test: {self.test_name} ===")
        TestContext.clear()
        
        yield
        
        # Teardown
        log.info(f"=== Finished Test: {self.test_name} ===")
        TestContext.clear()

    def assert_equals(self, actual, expected, message: str = ""):
        """
        Custom assertion with logging.
        
        Args:
            actual: Actual value
            expected: Expected value
            message: Optional custom error message
        """
        if message:
            assert actual == expected, message
        else:
            assert actual == expected, f"Expected {expected}, got {actual}"

    def log_step(self, step_description: str):
        """
        Log a test step for better traceability.
        
        Args:
            step_description: Description of the test step
        """
        log.info(f"STEP: {step_description}")


__all__ = ['BaseTest']
