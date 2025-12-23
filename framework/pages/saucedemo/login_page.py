"""
SauceDemo Login Page Object.

Demonstrates Page Object Model with a real working site.
"""

from selenium.webdriver.common.by import By
from framework.pages.base_page import BasePage


class SauceLoginPage(BasePage):
    """Page object for https://www.saucedemo.com/"""

    URL = "https://www.saucedemo.com/"

    # Locators
    USERNAME_INPUT = (By.ID, "user-name")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BTN = (By.ID, "login-button")
    ERROR_MSG = (By.CSS_SELECTOR, "h3[data-test='error']")
    APP_LOGO = (By.CLASS_NAME, "app_logo")

    def load(self):
        """Navigate to login page."""
        self.open(self.URL)

    def login(self, username, password):
        """Perform login action."""
        self.type(self.USERNAME_INPUT, username)
        self.type(self.PASSWORD_INPUT, password)
        self.click(self.LOGIN_BTN)

    def get_error_message(self):
        """Get login error message text."""
        if self.is_visible(self.ERROR_MSG):
            return self.get_text(self.ERROR_MSG)
        return ""

    def is_login_successful(self):
        """Verify successful login by checking for app logo."""
        return self.is_visible(self.APP_LOGO)
