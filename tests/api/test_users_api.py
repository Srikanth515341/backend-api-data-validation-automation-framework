import allure
import pytest

from framework.api.api_endpoints import APIEndpoints
from framework.validation.response_validator import ResponseValidator
from framework.utils.data_loader import DataLoader


@allure.epic("Backend API Automation Framework")
@allure.feature("Users API")
@pytest.mark.api
@pytest.mark.regression
class TestUsersAPI:

    @allure.story("Get all users")
    @allure.title("Validate fetching all users returns 200 and non-empty list")
    def test_get_users(self, api_client):
        with allure.step("Send GET request to fetch all users"):
            response = api_client.get(APIEndpoints.USERS)

        with allure.step("Validate response status code is 200"):
            ResponseValidator.validate_status_code(response, 200)

        with allure.step("Validate response body is a non-empty list"):
            response_json = response.json()
            ResponseValidator.validate_list_response(response_json)

    @allure.story("Get single user")
    @allure.title("Validate fetching a single user returns correct response")
    def test_get_single_user(self, api_client):
        with allure.step("Send GET request for user id 1"):
            response = api_client.get(f"{APIEndpoints.USERS}/1")

        with allure.step("Validate response status code is 200"):
            ResponseValidator.validate_status_code(response, 200)

        with allure.step("Validate response is not empty"):
            response_json = response.json()
            ResponseValidator.validate_response_not_empty(response_json)

        with allure.step("Validate required keys exist in response"):
            ResponseValidator.validate_key_exists(response_json, "id")
            ResponseValidator.validate_key_exists(response_json, "userName")
            ResponseValidator.validate_key_exists(response_json, "password")

    @allure.story("Create user")
    @allure.title("Validate creating a new user returns 200 and correct payload")
    def test_create_user(self, api_client):
        with allure.step("Load user payload from test data"):
            payload = DataLoader.load_json("users_payloads.json")[0]

        with allure.step("Send POST request to create a new user"):
            response = api_client.post(APIEndpoints.USERS, payload)

        with allure.step("Validate response status code is 200"):
            ResponseValidator.validate_status_code(response, 200)

        with allure.step("Validate created user response is not empty"):
            response_json = response.json()
            ResponseValidator.validate_response_not_empty(response_json)

        with allure.step("Validate created user fields match request payload"):
            ResponseValidator.validate_field_value(response_json, "id", payload["id"])
            ResponseValidator.validate_field_value(response_json, "userName", payload["userName"])
            ResponseValidator.validate_field_value(response_json, "password", payload["password"])

    @allure.story("Update user")
    @allure.title("Validate updating an existing user returns 200 and updated values")
    def test_update_user(self, api_client):
        with allure.step("Prepare updated user payload"):
            updated_payload = {
                "id": 1,
                "userName": "updated_testuser",
                "password": "updated_password123"
            }

        with allure.step("Send PUT request to update user id 1"):
            response = api_client.put(f"{APIEndpoints.USERS}/1", updated_payload)

        with allure.step("Validate response status code is 200"):
            ResponseValidator.validate_status_code(response, 200)

        with allure.step("Validate updated response body"):
            response_json = response.json()
            ResponseValidator.validate_response_not_empty(response_json)
            ResponseValidator.validate_field_value(response_json, "id", 1)
            ResponseValidator.validate_field_value(response_json, "userName", "updated_testuser")
            ResponseValidator.validate_field_value(response_json, "password", "updated_password123")

    @allure.story("Delete user")
    @allure.title("Validate deleting a user returns successful response")
    def test_delete_user(self, api_client):
        with allure.step("Send DELETE request for user id 1"):
            response = api_client.delete(f"{APIEndpoints.USERS}/1")

        with allure.step("Validate delete response status code is 200"):
            ResponseValidator.validate_status_code(response, 200)

    @allure.story("Negative testing")
    @allure.title("Validate fetching invalid user id returns expected behavior")
    @pytest.mark.smoke
    def test_get_invalid_user_id(self, api_client):
        with allure.step("Send GET request with invalid user id"):
            response = api_client.get(f"{APIEndpoints.USERS}/999999")

        with allure.step("Validate response status code"):
            assert response.status_code in [200, 404], \
                f"Expected 200 or 404 for invalid id behavior, but got {response.status_code}"
