from framework.pages.base_page import BasePage
from selenium.webdriver.common.by import By

class BankingLoginPage(BasePage):
    USER_INPUT = (By.ID, "username")
    PASS_INPUT = (By.ID, "password")
    LOGIN_BTN = (By.ID, "login-btn")

    def login(self, user, password):
        self.type(self.USER_INPUT, user)
        self.type(self.PASS_INPUT, password)
        self.click(self.LOGIN_BTN)
