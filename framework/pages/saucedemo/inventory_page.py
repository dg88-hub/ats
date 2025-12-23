"""
SauceDemo Inventory Page Object.
"""

from selenium.webdriver.common.by import By
from framework.pages.base_page import BasePage


class SauceInventoryPage(BasePage):
    """Page object for inventory/products page."""

    # Locators
    INVENTORY_ITEMS = (By.CLASS_NAME, "inventory_item")
    ADD_TO_CART_BTNS = (By.XPATH, "//button[contains(text(), 'Add to cart')]")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")

    def get_item_count(self):
        """Get number of items displayed."""
        return len(self.find_elements(self.INVENTORY_ITEMS))

    def add_first_item_to_cart(self):
        """Add the first available item to cart."""
        buttons = self.find_elements(self.ADD_TO_CART_BTNS)
        if buttons:
            buttons[0].click()

    def get_cart_count(self):
        """Get number of items in cart from badge."""
        if self.is_visible(self.CART_BADGE):
            return int(self.get_text(self.CART_BADGE))
        return 0
