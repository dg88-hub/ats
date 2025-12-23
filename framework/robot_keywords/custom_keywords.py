from robot.api import logger
from framework.utilities.config_loader import config_loader
from framework.data_management.data_factory import data_factory

class CustomKeywords:
    """
    Exposing Framework capabilities to Robot Framework.
    """

    def get_test_environment(self):
        """Return current environment from config."""
        env = config_loader.get("environment", "dev")
        logger.info(f"Current Environment: {env}")
        return env

    def generate_random_patient(self):
        """Return a dictionary of patient data."""
        data = data_factory.generate_patient_data()
        logger.info(f"Generated Patient: {data['first_name']} {data['last_name']}")
        return data
