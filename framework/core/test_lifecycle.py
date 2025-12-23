from framework.core.test_context import TestContext
from framework.utilities.logger import log

class TestLifecycle:
    """
    Centralized hook management for Setup/Teardown logic.
    """
    
    @staticmethod
    def on_test_start(name: str):
        log.info(f"=== START TEST: {name} ===")
        TestContext.clear()

    @staticmethod
    def on_test_end(name: str, status: str):
        log.info(f"=== END TEST: {name} | Status: {status} ===")
