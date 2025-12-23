# User Guide

## Writing a New UI Test

1.  **Create Page Object**: Add a new class in `framework/pages/[domain]/`.
    ```python
    class NewPage(BasePage):
        BUTTON = (By.ID, "btn")
        def do_action(self):
            self.click(self.BUTTON)
    ```

2.  **Create Test File**: Add `test_feature.py` in `tests/ui/[domain]/`.
    ```python
    def test_feature(driver):
        page = NewPage(driver)
        page.do_action()
    ```

3.  **Run Test**:
    ```bash
    poetry run pytest tests/ui/domain/test_feature.py
    ```

## Writing an API Test
1.  **Use API Client**:
    ```python
    def test_api_call(api_client):
        response = api_client.get("endpoint")
        assert response.status_code == 200
    ```
