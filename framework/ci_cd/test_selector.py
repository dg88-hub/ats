import subprocess
from typing import List

class TestSelector:
    """
    Intelligent test selection based on code changes.
    Implements test impact analysis.
    """

    def get_changed_files(self) -> List[str]:
        """Get list of changed files from git diff"""
        result = subprocess.run(
            ["git", "diff", "--name-only", "HEAD~1"],
            capture_output=True,
            text=True
        )
        return result.stdout.strip().split('\n')

    def select_affected_tests(self, changed_files: List[str]) -> List[str]:
        """Map changed files to test files"""
        test_files = []
        for file in changed_files:
            if file.startswith('framework/pages/'):
                test_files.append(f"tests/ui/{file.split('/')[-1].replace('.py', '_test.py')}")
            elif file.startswith('framework/api_client/'):
                test_files.append("tests/api/")
        return test_files
