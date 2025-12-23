import responses
from typing import Dict, Any

class ServiceVirtualization:
    """
    Mocking external services using 'responses' library.
    """
    
    @staticmethod
    def mock_response(url: str, method: str = "GET", json_data: Dict = None, status: int = 200):
        responses.add(
            method=method,
            url=url,
            json=json_data,
            status=status
        )

    @staticmethod
    def start():
        responses.start()

    @staticmethod
    def stop():
        responses.stop()
