import pytest
import sys
from framework.utilities.logger import log

class TestRunner:
    """
    Custom wrapper to run pytest programmatically with desired options.
    """

    def run_tests(self, args: list = None):
        if args is None:
            args = []
        
        log.info(f"Starting Test Run with args: {args}")
        exit_code = pytest.main(args)
        log.info(f"Test Run Completed with exit code: {exit_code}")
        return exit_code

if __name__ == "__main__":
    runner = TestRunner()
    runner.run_tests(sys.argv[1:])
