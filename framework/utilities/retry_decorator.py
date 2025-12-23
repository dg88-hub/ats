import time
from functools import wraps
from framework.utilities.logger import log

def retry(times=3, delay=1, exceptions=(Exception,)):
    """
    Decorator to retry a function multiple times.
    """
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            attempt = 0
            while attempt < times:
                try:
                    return func(*args, **kwargs)
                except exceptions as e:
                    attempt += 1
                    log.warning(f"Retry {attempt}/{times} for {func.__name__} due to: {e}")
                    time.sleep(delay)
            return func(*args, **kwargs) # One last try or raise
        return wrapper
    return decorator
