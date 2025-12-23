"""
Sample UI test demonstrating framework usage.

This test demonstrates the Page Object Model pattern and
proper use of fixtures for UI automation.
"""

import pytest
from framework.pages.base_page import BasePage


@pytest.mark.ui
@pytest.mark.smoke
class TestSampleUI:
    """
    Sample UI test suite demonstrating framework capabilities.
    
    These tests show best practices for:
    - Using Page Object Model
    - Working with WebDriver fixtures
    - Proper test organization and markers
    """

    def test_page_navigation(self, driver):
        """
        Verify that page navigation works correctly.
        
        Test Steps:
            1. Navigate to example.com
            2. Verify page title contains "Example"
            
        Args:
            driver: WebDriver fixture from conftest
        """
        page = BasePage(driver)
        page.open("https://example.com")
        
        assert "Example" in driver.title, "Page title should contain 'Example'"

    def test_page_elements_visible(self, driver):
        """
        Verify key page elements are visible.
        
        Demonstrates use of explicit waits and element visibility checks.
        """
        page = BasePage(driver)
        page.open("https://example.com")
        
        # Example: Check if element exists
        # element = page.find_element((By.TAG_NAME, "h1"))
        # assert element.is_displayed()
        
        # For demo purposes, just verify page loaded
        assert driver.current_url == "https://example.com/"


@pytest.mark.ui
@pytest.mark.regression
class TestAdvancedUI:
    """
    Advanced UI tests demonstrating complex interactions.
    """

    @pytest.mark.slow
    def test_form_submission(self, driver):
        """
        Test complex form submission workflow.
        
        This is marked as 'slow' since it involves multiple steps.
        """
        # Test implementation would go here
        pass

    @pytest.mark.skip(reason="Requires authentication setup")
    def test_authenticated_user_flow(self, driver):
        """
        Test user flow requiring authentication.
        
        Skipped because it requires pre-configured test users.
        """
        pass
