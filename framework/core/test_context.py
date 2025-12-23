from typing import Dict, Any

class TestContext:
    """
    Singleton for storing test execution context data to share between steps/hooks.
    """
    _context: Dict[str, Any] = {}

    @classmethod
    def set(cls, key: str, value: Any):
        cls._context[key] = value

    @classmethod
    def get(cls, key: str, default: Any = None) -> Any:
        return cls._context.get(key, default)

    @classmethod
    def clear(cls):
        cls._context = {}
