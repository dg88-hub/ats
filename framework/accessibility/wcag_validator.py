"""
Accessibility testing integration using Deque Axe-core.

This module provides utilities for automated accessibility testing,
checking for WCAG compliance violations.

Example:
    >>> from framework.accessibility.wcag_validator import WCAGValidator
    >>> validator = WCAGValidator(driver)
    >>> violations = validator.analyze()
"""

from selenium.webdriver.remote.webdriver import WebDriver
from axe_selenium_python import Axe
from typing import Dict, List, Any
from framework.utilities.logger import log


class WCAGValidator:
    """
    Validator for WCAG accessibility compliance.
    
    Wraps axe-selenium-python to inject Axe-core into the page
    and analyze for accessibility violations.
    
    Attributes:
        driver (WebDriver): Selenium WebDriver instance
        axe (Axe): Axe-core instance
    """

    def __init__(self, driver: WebDriver):
        """
        Initialize WCAG validator.
        
        Args:
            driver: Selenium WebDriver instance
        """
        self.driver = driver
        self.axe = Axe(driver)
        # Inject axe-core immediately
        self.axe.inject()

    def analyze(self) -> Dict[str, Any]:
        """
        Run accessibility analysis on current page.
        
        Returns:
            Dictionary containing full analysis results
            
        Example:
            >>> results = validator.analyze()
            >>> print(f"Found {len(results['violations'])} violations")
        """
        log.info("Running accessibility analysis (Axe-core)")
        results = self.axe.run()
        
        violation_count = len(results['violations'])
        if violation_count > 0:
            log.warning(f"Found {violation_count} accessibility violations")
        else:
            log.info("No accessibility violations found")
            
        return results

    def get_violations(self) -> List[Dict[str, Any]]:
        """
        Get only the list of violations.
        
        Returns:
            List of violation dictionaries
        """
        results = self.analyze()
        return results['violations']

    def assert_no_violations(self, tags: List[str] = None) -> None:
        """
        Assert that no accessibility violations exist.
        
        Args:
            tags: Optional list of tags to filter (e.g., ['wcag2a', 'wcag2aa'])
            
        Raises:
            AssertionError: If violations are found
        """
        # Note: axe-selenium-python run() method doesn't support tags directly in all versions
        # Filtering would typically happen on the results
        results = self.analyze()
        violations = results['violations']
        
        if tags:
            filtered_violations = []
            for violation in violations:
                if any(tag in violation['tags'] for tag in tags):
                    filtered_violations.append(violation)
            violations = filtered_violations

        if violations:
            report = self.axe.report(violations)
            raise AssertionError(f"Accessibility violations found:\n{report}")


__all__ = ['WCAGValidator']
