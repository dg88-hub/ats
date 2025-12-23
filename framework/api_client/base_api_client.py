import requests
from typing import Dict, Any, Optional
from framework.utilities.logger import log
import json

class BaseAPIClient:
    """
    Enterprise API Client Wrapper based on 'requests'.
    Supports all HTTP verbs, Auth handling, and Validation.
    """

    def __init__(self, base_url: str):
        self.base_url = base_url.rstrip('/')
        self.session = requests.Session()
        self.timeout = 30 
        self.headers = {
            "Content-Type": "application/json",
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        }

    def set_auth_token(self, token: str):
        """Set Bearer token for all subsequent requests."""
        self.session.headers.update({"Authorization": f"Bearer {token}"})

    def set_headers(self, headers: Dict):
        """Update session headers."""
        self.session.headers.update(headers)

    def _request(self, method: str, endpoint: str, **kwargs) -> requests.Response:
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        log.info(f"API {method}: {url}")
        
        try:
            response = self.session.request(
                method, 
                url, 
                timeout=self.timeout, 
                headers=self.headers,
                **kwargs
            )
            log.info(f"Response Status: {response.status_code} | Time: {response.elapsed.total_seconds()}s")
            return response
        except Exception as e:
            log.error(f"API Request Failed: {e}")
            raise

    # --- HTTP VERBS ---

    def get(self, endpoint: str, params: Dict = None) -> requests.Response:
        return self._request("GET", endpoint, params=params)

    def post(self, endpoint: str, json: Dict = None, data: Any = None) -> requests.Response:
        return self._request("POST", endpoint, json=json, data=data)

    def put(self, endpoint: str, json: Dict = None) -> requests.Response:
        return self._request("PUT", endpoint, json=json)
    
    def patch(self, endpoint: str, json: Dict = None) -> requests.Response:
        return self._request("PATCH", endpoint, json=json)

    def delete(self, endpoint: str) -> requests.Response:
        return self._request("DELETE", endpoint)

    def head(self, endpoint: str) -> requests.Response:
        return self._request("HEAD", endpoint)

    def options(self, endpoint: str) -> requests.Response:
        return self._request("OPTIONS", endpoint)

    # --- VALIDATION HELPERS ---

    def assert_status_code(self, response: requests.Response, expected_code: int):
        assert response.status_code == expected_code, \
            f"Expected {expected_code}, got {response.status_code}. Body: {response.text}"

    def assert_json_schema(self, response: requests.Response, schema: Dict):
        """Validate response JSON against a schema."""
        from jsonschema import validate
        validate(instance=response.json(), schema=schema)

    def get_json_path(self, response: requests.Response, path: str):
        """Extract value using dot notation (simple implementation)."""
        data = response.json()
        keys = path.split('.')
        for key in keys:
            if isinstance(data, list) and key.isdigit():
                 data = data[int(key)]
            else:
                data = data.get(key)
        return data
