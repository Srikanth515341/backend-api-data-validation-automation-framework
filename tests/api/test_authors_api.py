import allure
import pytest

from framework.api.api_endpoints import APIEndpoints
from framework.validation.response_validator import ResponseValidator
from framework.utils.data_loader import DataLoader


@allure.epic("Backend API Automation Framework")
@allure.feature("Authors API")
@pytest.mark.api
@pytest.mark.regression
class TestAuthorsAPI:

    @allure.story("Get all authors")
    @allure.title("Validate fetching all authors returns 200 and non-empty list")
    def test_get_authors(self, api_client):
        with allure.step("Send GET request to fetch all authors"):
            response = api_client.get(APIEndpoints.AUTHORS)

        with allure.step("Validate response status code is 200"):
            ResponseValidator.validate_status_code(response, 200)

        with allure.step("Validate response body is a non-empty list"):
            response_json = response.json()
            ResponseValidator.validate_list_response(response_json)

    @allure.story("Get single author")
    @allure.title("Validate fetching a single author returns correct response")
    def test_get_single_author(self, api_client):
        with allure.step("Send GET request for author id 1"):
            response = api_client.get(f"{APIEndpoints.AUTHORS}/1")

        with allure.step("Validate response status code is 200"):
            ResponseValidator.validate_status_code(response, 200)

        with allure.step("Validate response is not empty"):
            response_json = response.json()
            ResponseValidator.validate_response_not_empty(response_json)

        with allure.step("Validate required keys exist in response"):
            ResponseValidator.validate_key_exists(response_json, "id")
            ResponseValidator.validate_key_exists(response_json, "idBook")
            ResponseValidator.validate_key_exists(response_json, "firstName")
            ResponseValidator.validate_key_exists(response_json, "lastName")

    @allure.story("Create author")
    @allure.title("Validate creating a new author returns 200 and correct payload")
    def test_create_author(self, api_client):
        with allure.step("Load author payload from test data"):
            payload = DataLoader.load_json("authors_payloads.json")[0]

        with allure.step("Send POST request to create a new author"):
            response = api_client.post(APIEndpoints.AUTHORS, payload)

        with allure.step("Validate response status code is 200"):
            ResponseValidator.validate_status_code(response, 200)

        with allure.step("Validate created author response is not empty"):
            response_json = response.json()
            ResponseValidator.validate_response_not_empty(response_json)

        with allure.step("Validate created author fields match request payload"):
            ResponseValidator.validate_field_value(response_json, "id", payload["id"])
            ResponseValidator.validate_field_value(response_json, "idBook", payload["idBook"])
            ResponseValidator.validate_field_value(response_json, "firstName", payload["firstName"])
            ResponseValidator.validate_field_value(response_json, "lastName", payload["lastName"])

    @allure.story("Update author")
    @allure.title("Validate updating an existing author returns 200 and updated values")
    def test_update_author(self, api_client):
        with allure.step("Prepare updated author payload"):
            updated_payload = {
                "id": 1,
                "idBook": 1,
                "firstName": "UpdatedFirstName",
                "lastName": "UpdatedLastName"
            }

        with allure.step("Send PUT request to update author id 1"):
            response = api_client.put(f"{APIEndpoints.AUTHORS}/1", updated_payload)

        with allure.step("Validate response status code is 200"):
            ResponseValidator.validate_status_code(response, 200)

        with allure.step("Validate updated response body"):
            response_json = response.json()
            ResponseValidator.validate_response_not_empty(response_json)
            ResponseValidator.validate_field_value(response_json, "id", 1)
            ResponseValidator.validate_field_value(response_json, "firstName", "UpdatedFirstName")
            ResponseValidator.validate_field_value(response_json, "lastName", "UpdatedLastName")

    @allure.story("Delete author")
    @allure.title("Validate deleting an author returns successful response")
    def test_delete_author(self, api_client):
        with allure.step("Send DELETE request for author id 1"):
            response = api_client.delete(f"{APIEndpoints.AUTHORS}/1")

        with allure.step("Validate delete response status code is 200"):
            ResponseValidator.validate_status_code(response, 200)

    @allure.story("Negative testing")
    @allure.title("Validate fetching invalid author id returns expected behavior")
    @pytest.mark.smoke
    def test_get_invalid_author_id(self, api_client):
        with allure.step("Send GET request with invalid author id"):
            response = api_client.get(f"{APIEndpoints.AUTHORS}/999999")

        with allure.step("Validate response status code"):
            assert response.status_code in [200, 404], \
                f"Expected 200 or 404 for invalid id behavior, but got {response.status_code}"
