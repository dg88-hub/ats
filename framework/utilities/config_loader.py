"""
Configuration loader for environment-specific settings.

This module provides centralized configuration management for the framework,
supporting multiple environments (dev, qa, staging, production).

Example:
    >>> from framework.utilities.config_loader import config_loader
    >>> base_url = config_loader.get('base_url')
    >>> timeout = config_loader.get('timeouts.explicit', default=30)
"""

import yaml
import os
from pathlib import Path
from typing import Any, Dict
from framework.utilities.logger import log


class ConfigLoader:
    """
    Configuration loader supporting YAML-based environment configs.
    
    Attributes:
        env (str): Current environment (dev/qa/staging/production)
        config (dict): Loaded configuration dictionary
    """

    def __init__(self, env: str = None):
        """
        Initialize ConfigLoader with specified environment.
        
        Args:
            env: Environment name. If None, reads from ENV environment variable
                 or defaults to 'dev'
        """
        self.env = env or os.getenv('ENV', 'dev')
        self.config_dir = Path(__file__).parent.parent.parent / 'config' / 'environments'
        self.config = self._load_config()

    def _load_config(self) -> Dict[str, Any]:
        """
        Load configuration from YAML file for current environment.
        
        Returns:
            Dictionary containing configuration values
            
        Raises:
            FileNotFoundError: If config file for environment doesn't exist
        """
        config_file = self.config_dir / f'{self.env}.yaml'
        
        if not config_file.exists():
            log.warning(f"Config file {config_file} not found, using defaults")
            return {}
            
        log.info(f"Loading config from {config_file}")
        with open(config_file, 'r') as f:
            return yaml.safe_load(f) or {}

    def get(self, key: str, default: Any = None) -> Any:
        """
        Get configuration value using dot notation.
        
        Args:
            key: Configuration key (supports dot notation, e.g. 'database.host')
            default: Default value if key not found
            
        Returns:
            Configuration value or default
            
        Example:
            >>> config_loader.get('base_url')
            'https://qa.example.com'
            >>> config_loader.get('timeouts.implicit', 10)
            10
        """
        keys = key.split('.')
        value = self.config
        
        for k in keys:
            if isinstance(value, dict):
                value = value.get(k)
            else:
                return default
                
        return value if value is not None else default

    def reload(self):
        """Reload configuration from file (useful for dynamic config changes)"""
        self.config = self._load_config()


# Global singleton instance
config_loader = ConfigLoader()
