"""
Flaky test detector for identifying unstable tests.

This module analyzes test history to identify tests that
intermittently fail, helping maintain test suite reliability.

Example:
    >>> from framework.ci_cd.flaky_test_detector import FlakyDetector
    >>> detector = FlakyDetector()
    >>> flaky_tests = detector.detect_flaky_tests()
"""

from typing import List, Dict
import json
from pathlib import Path
from framework.utilities.logger import log


class FlakyTestDetector:
    """
    Detector for identifying flaky/unstable tests.
    
    Analyzes test execution history to find tests that sometimes
    pass and sometimes fail, indicating instability.
    
    Attributes:
        history_file (Path): Path to test history JSON file
        threshold (float): Failure rate threshold for flaky detection
    """

    def __init__(self, history_file: str = "resources/reports/test_history.json", 
                 threshold: float = 0.2):
        """
        Initialize flaky test detector.
        
        Args:
            history_file: Path to test execution history
            threshold: Failure rate threshold (0.2 = 20% failure rate)
        """
        self.history_file = Path(history_file)
        self.threshold = threshold

    def detect_flaky_tests(self) -> List[Dict[str, any]]:
        """
        Detect flaky tests from execution history.
        
        Returns:
            List of flaky tests with statistics
            
        Example:
            >>> detector = FlakyDetector(threshold=0.15)
            >>> flaky = detector.detect_flaky_tests()
            >>> for test in flaky:
            ...     print(f"{test['name']}: {test['failure_rate']:.1%}")
        """
        if not self.history_file.exists():
            log.warning(f"History file not found: {self.history_file}")
            return []
        
        with open(self.history_file, 'r') as f:
            history = json.load(f)
        
        flaky_tests = []
        
        for test_name, executions in history.items():
            total = len(executions)
            failures = sum(1 for e in executions if e['status'] == 'failed')
            
            if total > 0:
                failure_rate = failures / total
                
                # Test is flaky if it has both passes and failures
                # and failure rate is within threshold
                if 0 < failure_rate < 1.0 and failure_rate <= self.threshold:
                    flaky_tests.append({
                        'name': test_name,
                        'total_runs': total,
                        'failures': failures,
                        'failure_rate': failure_rate
                    })
        
        log.info(f"Detected {len(flaky_tests)} flaky tests")
        return flaky_tests

    def quarantine_flaky_tests(self, flaky_tests: List[Dict]) -> None:
        """
        Mark flaky tests for quarantine.
        
        Adds @pytest.mark.flaky decorator recommendations to identified tests.
        
        Args:
            flaky_tests: List of flaky test dictionaries
        """
        quarantine_file = Path("resources/reports/quarantined_tests.txt")
        quarantine_file.parent.mkdir(parents=True, exist_ok=True)
        
        with open(quarantine_file, 'w') as f:
            f.write("# Quarantined Flaky Tests\n\n")
            for test in flaky_tests:
                f.write(f"{test['name']}: {test['failure_rate']:.1%} failure rate\n")
        
        log.info(f"Quarantined {len(flaky_tests)} tests to {quarantine_file}")


__all__ = ['FlakyTestDetector']
