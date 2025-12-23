"""
Chaos Engineering fault injection utilities.

This module helps simulate system failures to test application resilience,
such as network latency, service downtime, and resource exhaustion.

Example:
    >>> from framework.chaos.fault_injection import chaos
    >>> chaos.simulate_latency(delay=2.0)
"""

import time
import random
import threading
from typing import Callable, Any
from framework.utilities.logger import log


class FaultInjector:
    """
    Injector for simulating system faults.
    
    Provides methods to introduce artificial failures into test execution
    to verify system resilience and error handling.
    """

    @staticmethod
    def simulate_latency(min_seconds: float = 0.5, max_seconds: float = 2.0) -> None:
        """
        Simulate network latency by sleeping.
        
        Args:
            min_seconds: Minimum delay in seconds
            max_seconds: Maximum delay in seconds
            
        Example:
            >>> chaos.simulate_latency(1, 3)
        """
        delay = random.uniform(min_seconds, max_seconds)
        log.info(f"Simulating network latency: {delay:.2f}s")
        time.sleep(delay)

    @staticmethod
    def simulate_exception(exception_class: type = Exception, 
                          message: str = "Simulated Failure",
                          probability: float = 1.0) -> None:
        """
        Simulate a random exception.
        
        Args:
            exception_class: Class of exception to raise
            message: Exception message
            probability: Probability of raising (0.0 to 1.0)
        """
        if random.random() < probability:
            log.warning(f"Simulating exception: {exception_class.__name__}")
            raise exception_class(message)

    @staticmethod
    def network_partition(duration: int = 5):
        """
        Simulate network partition (mock).
        
        In a real scenario, this might modify iptables or container networking.
        Here it just logs the event.
        """
        log.warning(f"Simulating network partition for {duration} seconds")
        # Real implementation would block network traffic
        time.sleep(duration)
        log.info("Network partition resolved")


# Global instance
chaos = FaultInjector()
fault_injection = FaultInjector()  # Alias for backward compatibility

__all__ = ['FaultInjector', 'chaos', 'fault_injection']
