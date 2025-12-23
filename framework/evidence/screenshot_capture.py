from selenium.webdriver import WebDriver
from datetime import datetime
from pathlib import Path
from framework.utilities.logger import log

class ScreenshotManager:
    """
    Manages capturing and organizing screenshots for test evidence.
    """

    def __init__(self, driver: WebDriver):
        self.driver = driver
        self.base_dir = Path("resources/reports/screenshots")
        self.base_dir.mkdir(parents=True, exist_ok=True)

    def capture(self, test_name: str, step_name: str = "custom"):
        """Capture screenshot with timestamped filename."""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{test_name}_{step_name}_{timestamp}.png"
        path = self.base_dir / filename
        
        try:
            self.driver.save_screenshot(str(path))
            log.info(f"Screenshot captured: {path}")
            return str(path)
        except Exception as e:
            log.error(f"Failed to capture screenshot: {e}")
            return None
