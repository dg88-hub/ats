"""
UI Tests using SauceDemo (Working Example).

These tests run against https://www.saucedemo.com/ to demonstrate
real framework capabilities including POM, fixtures, and assertions.
"""

import pytest
from framework.pages.saucedemo.login_page import SauceLoginPage
from framework.pages.saucedemo.inventory_page import SauceInventoryPage


@pytest.mark.ui
@pytest.mark.smoketest
class TestSauceDemoUI:
    """Working UI tests for SauceDemo."""

    def test_valid_login(self, driver):
        """Verify successful login with valid credentials."""
        login_page = SauceLoginPage(driver)
        login_page.load()
        login_page.login("standard_user", "secret_sauce")
        
        assert login_page.is_login_successful(), "Login failed for valid user"

    def test_locked_out_user(self, driver):
        """Verify error message for locked out user."""
        login_page = SauceLoginPage(driver)
        login_page.load()
        login_page.login("locked_out_user", "secret_sauce")
        
        error = login_page.get_error_message()
        assert "locked out" in error, f"Unexpected error: {error}"

    def test_add_to_cart(self, driver):
        """Verify adding item to cart updates badge."""
        # 1. Login
        login_page = SauceLoginPage(driver)
        login_page.load()
        login_page.login("standard_user", "secret_sauce")
        
        # 2. Add item
        inventory_page = SauceInventoryPage(driver)
        initial_count = inventory_page.get_cart_count()
        inventory_page.add_first_item_to_cart()
        
        # 3. Verify
        new_count = inventory_page.get_cart_count()
        assert new_count == initial_count + 1, "Cart count did not increment"
