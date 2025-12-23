from framework.pages.base_page import BasePage
from selenium.webdriver.common.by import By

class PatientRegistrationPage(BasePage):
    """
    Page Object for Patient Registration.
    Handles interaction with the registration form.
    """
    
    # Locators
    FIRST_NAME_INPUT = (By.ID, "firstName")
    LAST_NAME_INPUT = (By.ID, "lastName")
    DOB_INPUT = (By.ID, "dob")
    SSN_INPUT = (By.ID, "ssn")
    SUBMIT_BUTTON = (By.ID, "registerBtn")
    SUCCESS_MESSAGE = (By.CLASS_NAME, "alert-success")
    ERROR_MESSAGE = (By.CLASS_NAME, "alert-danger")

    def register_patient(self, first_name: str, last_name: str, dob: str, ssn: str):
        """Fill and submit registration form."""
        self.type(self.FIRST_NAME_INPUT, first_name)
        self.type(self.LAST_NAME_INPUT, last_name)
        self.type(self.DOB_INPUT, dob)
        self.type(self.SSN_INPUT, ssn)
        self.click(self.SUBMIT_BUTTON)

    def is_registration_successful(self) -> bool:
        """Check if success message is displayed."""
        return self.is_visible(self.SUCCESS_MESSAGE)

    def get_error_message(self) -> str:
        """Get error text validation."""
        return self.get_text(self.ERROR_MESSAGE)
