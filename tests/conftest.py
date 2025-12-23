"""
Pytest configuration and shared fixtures.

This module contains pytest configuration, hooks, and shared fixtures
that are available to all test files.

Fixtures:
    - driver: WebDriver instance for UI tests
    - api_client: API client for REST testing
    - db_connection: Database connection for DB tests
"""

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from framework.api_client.base_api_client import BaseAPIClient
from framework.database.db_manager import DBManager
from framework.utilities.config_loader import config_loader
from framework.utilities.logger import log


@pytest.fixture(scope="function")
def driver():
    """
    Selenium WebDriver fixture for UI tests.
    
    Yields:
        WebDriver instance configured for testing
        
    Teardown:
        Automatically closes browser after test
        
    Example:
        def test_login(driver):
            driver.get("https://example.com")
            assert "Example" in driver.title
    """
    log.info("Initializing WebDriver")
    
    options = ChromeOptions()
    options.add_argument('--headless')
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    
    driver = webdriver.Chrome(options=options)
    driver.maximize_window()
    driver.implicitly_wait(10)
    
    yield driver
    
    log.info("Closing WebDriver")
    driver.quit()


@pytest.fixture(scope="session")
def api_client():
    """
    API client fixture for REST API tests.
    
    Yields:
        BaseAPIClient instance configured with base URL
        
    Example:
        def test_get_users(api_client):
            response = api_client.get("/users")
            assert response.status_code == 200
    """
    base_url = config_loader.get('api_url', 'https://api.example.com')
    log.info(f"Creating API client for {base_url}")
    
    client = BaseAPIClient(base_url)
    return client


@pytest.fixture(scope="session")
def db_connection():
    """
    Database connection fixture.
    
    Yields:
        DBManager instance for database operations
        
    Example:
        def test_user_exists(db_connection):
            result = db_connection.execute_query("SELECT * FROM users")
            assert len(result) > 0
    """
    # Using SQLite for demo purposes
    connection_string = "sqlite:///:memory:"
    log.info("Creating database connection")
    
    db = DBManager(connection_string)
    return db


def pytest_configure(config):
    """
    Pytest configuration hook.
    
    Registers custom markers for test categorization.
    """
    config.addinivalue_line(
        "markers", "smoke: mark test as smoke test"
    )
    config.addinivalue_line(
        "markers", "regression: mark test as regression test"
    )


def pytest_runtest_setup(item):
    """
    Hook called before each test execution.
    
    Logs test start information.
    """
    log.info(f"Starting test: {item.nodeid}")


def pytest_runtest_teardown(item, nextitem):
    """
    Hook called after each test execution.
    
    Logs test completion.
    """
    log.info(f"Completed test: {item.nodeid}")


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    Hook to capture test results for reporting.
    
    Attaches test outcome to the item for use in fixtures.
    """
    outcome = yield
    rep = outcome.get_result()
    
    setattr(item, f"rep_{rep.when}", rep)
    
    if rep.failed:
        log.error(f"Test failed: {item.nodeid}")
        log.error(f"Error: {call.excinfo}")
