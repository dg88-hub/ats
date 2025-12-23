"""
Parallel test executor for distributed testing.

This module provides utilities for running tests in parallel across
multiple workers, improving test execution speed.

Example:
    >>> from framework.ci_cd.parallel_executor import ParallelExecutor
    >>> executor = ParallelExecutor(workers=4)
    >>> executor.run_tests('tests/')
"""

import subprocess
from typing import List, Optional
from framework.utilities.logger import log


class ParallelExecutor:
    """
    Executor for running tests in parallel using pytest-xdist.
    
    Distributes tests across multiple CPU cores or workers
    to reduce total execution time.
    
    Attributes:
        workers (int): Number of parallel workers
        distributed (bool): Whether to use distributed execution
    """

    def __init__(self, workers: int = 4, distributed: bool = False):
        """
        Initialize parallel executor.
        
        Args:
            workers: Number of parallel workers (default: 4)
            distributed: Enable distributed execution across machines
        """
        self.workers = workers
        self.distributed = distributed

    def run_tests(self, test_path: str, markers: Optional[str] = None) -> int:
        """
        Run tests in parallel.
        
        Args:
            test_path: Path to tests (file or directory)
            markers: Optional pytest markers (e.g., 'smoke', 'regression')
            
        Returns:
            Exit code (0 = success, non-zero = failure)
            
        Example:
            >>> executor = ParallelExecutor(workers=8)
            >>> exit_code = executor.run_tests('tests/', markers='smoke')
            >>> assert exit_code == 0
        """
        cmd = [
            'pytest',
            test_path,
            f'-n={self.workers}',  # pytest-xdist parallel execution
            '--dist=loadscope',  # Distribute by test scope
            '-v'
        ]
        
        if markers:
            cmd.extend(['-m', markers])
        
        log.info(f"Running tests with {self.workers} workers: {' '.join(cmd)}")
        
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        log.info(f"Tests completed with exit code: {result.returncode}")
        
        return result.returncode

    def get_optimal_workers(self) -> int:
        """
        Calculate optimal number of workers based on CPU count.
        
        Returns:
            Recommended number of workers
        """
        import multiprocessing
        cpu_count = multiprocessing.cpu_count()
        # Use CPU count - 1 to leave one core free
        return max(1, cpu_count - 1)


__all__ = ['ParallelExecutor']
