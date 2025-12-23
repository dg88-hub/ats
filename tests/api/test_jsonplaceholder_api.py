"""
API Tests using JSONPlaceholder (Working Example).

These tests run against https://jsonplaceholder.typicode.com/ to demonstrate
real REST API testing capabilities without Cloudflare blocking.
"""

import pytest
from framework.api_client.base_api_client import BaseAPIClient


@pytest.mark.api
@pytest.mark.smoketest
class TestJsonPlaceholderAPI:
    """Working API tests for JSONPlaceholder."""

    @pytest.fixture(scope="class")
    def api_client(self):
        """Custom client for JSONPlaceholder API."""
        return BaseAPIClient("https://jsonplaceholder.typicode.com")

    def test_get_posts(self, api_client):
        """Verify listing posts returns 200 and data."""
        response = api_client.get("/posts")
        
        api_client.assert_status_code(response, 200)
        
        data = response.json()
        assert len(data) > 0
        assert 'userId' in data[0]
        assert 'title' in data[0]

    def test_create_post(self, api_client):
        """Verify create post."""
        post_data = {
            "title": "foo",
            "body": "bar",
            "userId": 1
        }
        
        response = api_client.post("/posts", json=post_data)
        
        api_client.assert_status_code(response, 201)
        
        response_data = response.json()
        assert response_data['title'] == "foo"
        assert 'id' in response_data

    def test_update_post(self, api_client):
        """Verify update post (PUT)."""
        update_data = {
            "id": 1,
            "title": "foo updated",
            "body": "bar updated",
            "userId": 1
        }
        response = api_client.put("/posts/1", json=update_data)
        
        api_client.assert_status_code(response, 200)
        assert response.json()['title'] == "foo updated"

    def test_delete_post(self, api_client):
        """Verify delete post."""
        response = api_client.delete("/posts/1")
        api_client.assert_status_code(response, 200)

    def test_not_found(self, api_client):
        """Verify 404 for non-existent resource."""
        response = api_client.get("/posts/999999")
        api_client.assert_status_code(response, 404)
