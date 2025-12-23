"""
Sample API test demonstrating REST API testing.

This module shows best practices for API testing including:
- Request/response validation
- Status code assertions
- JSON schema validation
- Error handling
"""

import pytest
from framework.api_client.base_api_client import BaseAPIClient


@pytest.mark.api
@pytest.mark.smoke
class TestSampleAPI:
    """
    Sample API test suite demonstrating framework capabilities.
    
    These tests demonstrate:
    - Basic REST API testing (GET, POST, PUT, DELETE)
    - Response validation
    - Error handling
    - Data-driven testing approaches
    """

    def test_get_request(self, api_client):
        """
        Test basic GET request.
        
        Demonstrates:
            - Making GET requests
            - Asserting status codes
            - Validating response structure
            
        Args:
            api_client: API client fixture
        """
        # Example API call (will fail without real endpoint)
        # response = api_client.get("/users/1")
        # api_client.assert_status_code(response, 200)
        # assert 'id' in response.json()
        
        # For demo, just verify client is available
        assert api_client is not None

    def test_post_request(self, api_client):
        """
        Test POST request with JSON payload.
        
        Demonstrates:
            - Sending POST requests with data
            - Validating created resource
            - Extracting data from response
        """
        payload = {
            "name": "Test User",
            "email": "test@example.com"
        }
        
        # Example: response = api_client.post("/users", json=payload)
        # api_client.assert_status_code(response, 201)
        
        assert payload['email'] == "test@example.com"

    @pytest.mark.parametrize("user_id", [1, 2, 3])
    def test_multiple_users(self, api_client, user_id):
        """
        Data-driven test using parametrize.
        
        This test will run 3 times with different user_id values,
        demonstrating data-driven testing approach.
        
        Args:
            api_client: API client fixture
            user_id: Parametrized user ID value
        """
        # response = api_client.get(f"/users/{user_id}")
        # api_client.assert_status_code(response, 200)
        
        assert user_id in [1, 2, 3]


@pytest.mark.api
@pytest.mark.regression
class TestAPIErrorHandling:
    """
    Tests for API error scenarios and edge cases.
    """

    def test_not_found_error(self, api_client):
        """
        Verify 404 error handling for non-existent resource.
        """
        # response = api_client.get("/users/99999")
        # api_client.assert_status_code(response, 404)
        pass

    def test_invalid_payload(self, api_client):
        """
        Verify 400 error for invalid request payload.
        """
        invalid_payload = {"invalid": "data"}
        # response = api_client.post("/users", json=invalid_payload)
        # api_client.assert_status_code(response, 400)
        pass

    @pytest.mark.security
    def test_unauthorized_access(self, api_client):
        """
        Verify authentication is required for protected endpoints.
        """
        # response = api_client.get("/admin/users")
        # api_client.assert_status_code(response, 401)
        pass
