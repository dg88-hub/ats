from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.remote.webelement import WebElement
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from framework.utilities.logger import log
import time

class BasePage:
    """
    Enterprise-grade Page Object Model Base Class.
    Includes comprehensive wrappers for all Selenium interactions.
    """

    def __init__(self, driver: WebDriver, timeout: int = 20):
        self.driver = driver
        self.timeout = timeout
        self.wait = WebDriverWait(driver, timeout)
        self.actions = ActionChains(driver)

    def open(self, url: str):
        """Navigate to a URL."""
        log.info(f"Navigating to {url}")
        self.driver.get(url)

    def find_element(self, locator: tuple) -> WebElement:
        """Find a single element with wait."""
        return self.wait.until(EC.presence_of_element_located(locator))

    def find_elements(self, locator: tuple) -> list[WebElement]:
        """Find multiple elements."""
        return self.driver.find_elements(*locator)

    def click(self, locator: tuple):
        """Wait for element to be clickable and click."""
        try:
            log.info(f"Clicking element: {locator}")
            element = self.wait.until(EC.element_to_be_clickable(locator))
            self.highlight(element)
            element.click()
        except TimeoutException:
            log.error(f"Timeout clicking element: {locator}")
            raise

    def type(self, locator: tuple, text: str):
        """Clear and type text into element."""
        log.info(f"Typing '{text}' into {locator}")
        element = self.find_element(locator)
        self.highlight(element)
        element.clear()
        element.send_keys(text)

    def get_text(self, locator: tuple) -> str:
        """Get text of an element."""
        return self.find_element(locator).text

    def is_visible(self, locator: tuple) -> bool:
        """Check if element is visible."""
        try:
            return self.wait.until(EC.visibility_of_element_located(locator)).is_displayed()
        except TimeoutException:
            return False

    # --- ADVANCED ACTIONS ---

    def js_click(self, locator: tuple):
        """Click element using JavaScript (bypasses overlays)."""
        log.info(f"JS Clicking element: {locator}")
        element = self.find_element(locator)
        self.driver.execute_script("arguments[0].click();", element)

    def scroll_into_view(self, locator: tuple):
        """Scroll element into viewport."""
        element = self.find_element(locator)
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)

    def highlight(self, element: WebElement):
        """Visual debugging: Highlight element with red border."""
        self.driver.execute_script("arguments[0].style.border='3px solid red'", element)

    def upload_file(self, locator: tuple, file_path: str):
        """Upload file to input[type='file']."""
        log.info(f"Uploading file {file_path} to {locator}")
        element = self.driver.find_element(*locator)
        element.send_keys(file_path)

    def hover(self, locator: tuple):
        """Mouse hover over element."""
        element = self.find_element(locator)
        self.actions.move_to_element(element).perform()

    def drag_and_drop(self, source_loc: tuple, target_loc: tuple):
        """Drag source element to target."""
        source = self.find_element(source_loc)
        target = self.find_element(target_loc)
        self.actions.drag_and_drop(source, target).perform()

    # --- FRAMES & WINDOWS ---

    def switch_to_frame(self, locator: tuple):
        """Switch context to an iframe."""
        frame = self.find_element(locator)
        self.wait.until(EC.frame_to_be_available_and_switch_to_it(frame))

    def switch_to_default_content(self):
        """Switch back to main content."""
        self.driver.switch_to.default_content()

    def handle_alert(self, accept: bool = True):
        """Accept or dismiss alert."""
        alert = self.wait.until(EC.alert_is_present())
        if accept:
            alert.accept()
        else:
            alert.dismiss()

    # --- SHADOW DOM ---

    def get_shadow_root(self, host_locator: tuple):
        """Get shadow root of an element to traverse Shadow DOM."""
        host = self.find_element(host_locator)
        return self.driver.execute_script("return arguments[0].shadowRoot", host)
