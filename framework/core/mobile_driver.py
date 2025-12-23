"""
Appium integration for mobile testing (Android/iOS).

This module provides base classes and utilities for mobile automation
using Appium, extending the standard WebDriver functionality.

Example:
    >>> from framework.core.mobile_driver import MobileDriver
    >>> driver = MobileDriver("Android").get_driver()
"""

from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.options.ios import XCUITestOptions
from typing import Optional, Dict
from framework.utilities.logger import log
from framework.utilities.config_loader import config_loader


class MobileDriverFactory:
    """
    Factory for creating Appium drivers.
    
    Supports Android (UiAutomator2) and iOS (XCUITest) driver initialization
    based on configuration.
    """

    @staticmethod
    def get_driver(platform: str, device_name: str = None, 
                  app_path: str = None) -> webdriver.Remote:
        """
        Initialize and return Appium driver.
        
        Args:
            platform: 'Android' or 'iOS'
            device_name: Name of device/emulator
            app_path: Path to .apk or .app file
            
        Returns:
            Appium WebDriver instance
        """
        hub_url = config_loader.get("mobile.hub_url", "http://localhost:4723")
        
        log.info(f"Initializing Mobile Driver for {platform} on {hub_url}")
        
        if platform.lower() == 'android':
            options = UiAutomator2Options()
            options.platform_name = 'Android'
            options.automation_name = 'UiAutomator2'
            options.device_name = device_name or 'Android Emulator'
            if app_path:
                options.app = app_path
            
        elif platform.lower() == 'ios':
            options = XCUITestOptions()
            options.platform_name = 'iOS'
            options.automation_name = 'XCUITest'
            options.device_name = device_name or 'iPhone Simulator'
            if app_path:
                options.app = app_path
                
        else:
            raise ValueError(f"Unsupported mobile platform: {platform}")
            
        return webdriver.Remote(hub_url, options=options)


__all__ = ['MobileDriverFactory']
