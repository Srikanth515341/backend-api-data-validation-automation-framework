import allure
import pytest

from framework.api.api_endpoints import APIEndpoints
from framework.validation.response_validator import ResponseValidator
from framework.validation.schema_validator import SchemaValidator


@allure.epic("Backend API Automation Framework")
@allure.feature("Books API")
@pytest.mark.api
@pytest.mark.regression
class TestBooksAPI:

    @allure.story("Get all books")
    @allure.title("Validate fetching all books returns 200 and non-empty list")
    def test_get_books(self, api_client):
        with allure.step("Send GET request to fetch all books"):
            response = api_client.get(APIEndpoints.BOOKS)

        with allure.step("Validate response status code is 200"):
            ResponseValidator.validate_status_code(response, 200)

        with allure.step("Validate response body is a non-empty list"):
            response_json = response.json()
            ResponseValidator.validate_list_response(response_json)

    @allure.story("Get single book")
    @allure.title("Validate fetching a single book returns correct schema")
    def test_get_single_book(self, api_client):
        with allure.step("Send GET request for book id 1"):
            response = api_client.get(f"{APIEndpoints.BOOKS}/1")

        with allure.step("Validate response status code is 200"):
            ResponseValidator.validate_status_code(response, 200)

        with allure.step("Validate response is not empty"):
            response_json = response.json()
            ResponseValidator.validate_response_not_empty(response_json)

        with allure.step("Validate required keys exist in response"):
            ResponseValidator.validate_key_exists(response_json, "id")
            ResponseValidator.validate_key_exists(response_json, "title")
            ResponseValidator.validate_key_exists(response_json, "description")
            ResponseValidator.validate_key_exists(response_json, "pageCount")
            ResponseValidator.validate_key_exists(response_json, "excerpt")
            ResponseValidator.validate_key_exists(response_json, "publishDate")

        with allure.step("Validate response matches book schema"):
            SchemaValidator.validate_schema("book_schema.json", response_json)

    @allure.story("Create book")
    @allure.title("Validate creating a new book returns 200 and correct payload")
    def test_create_book(self, api_client, unique_book_payload):
        with allure.step("Send POST request to create a new book"):
            response = api_client.post(APIEndpoints.BOOKS, unique_book_payload)

        with allure.step("Validate response status code is 200"):
            ResponseValidator.validate_status_code(response, 200)

        with allure.step("Validate created book response is not empty"):
            response_json = response.json()
            ResponseValidator.validate_response_not_empty(response_json)

        with allure.step("Validate created book fields match request payload"):
            ResponseValidator.validate_field_value(response_json, "id", unique_book_payload["id"])
            ResponseValidator.validate_field_value(response_json, "title", unique_book_payload["title"])
            ResponseValidator.validate_field_value(response_json, "description", unique_book_payload["description"])
            ResponseValidator.validate_field_value(response_json, "pageCount", unique_book_payload["pageCount"])
            ResponseValidator.validate_field_value(response_json, "excerpt", unique_book_payload["excerpt"])

        with allure.step("Validate publishDate logically matches request payload"):
            expected_date = unique_book_payload["publishDate"].replace(".000Z", "").replace("Z", "")
            actual_date = response_json["publishDate"].replace(".000Z", "").replace("Z", "")
            assert actual_date == expected_date, \
                f"Expected publishDate '{unique_book_payload['publishDate']}', but got '{response_json['publishDate']}'"

    @allure.story("Update book")
    @allure.title("Validate updating an existing book returns 200 and updated values")
    def test_update_book(self, api_client, unique_book_payload):
        with allure.step("Create a payload for updating book id 1"):
            updated_payload = unique_book_payload.copy()
            updated_payload["id"] = 1
            updated_payload["title"] = "Updated Automation Testing Book"

        with allure.step("Send PUT request to update book id 1"):
            response = api_client.put(f"{APIEndpoints.BOOKS}/1", updated_payload)

        with allure.step("Validate response status code is 200"):
            ResponseValidator.validate_status_code(response, 200)

        with allure.step("Validate updated response body"):
            response_json = response.json()
            ResponseValidator.validate_response_not_empty(response_json)
            ResponseValidator.validate_field_value(response_json, "id", 1)
            ResponseValidator.validate_field_value(response_json, "title", "Updated Automation Testing Book")

    @allure.story("Delete book")
    @allure.title("Validate deleting a book returns successful response")
    def test_delete_book(self, api_client):
        with allure.step("Send DELETE request for book id 1"):
            response = api_client.delete(f"{APIEndpoints.BOOKS}/1")

        with allure.step("Validate delete response status code is 200"):
            ResponseValidator.validate_status_code(response, 200)

    @allure.story("Negative testing")
    @allure.title("Validate fetching invalid book id returns expected behavior")
    @pytest.mark.smoke
    def test_get_invalid_book_id(self, api_client):
        with allure.step("Send GET request with invalid book id"):
            response = api_client.get(f"{APIEndpoints.BOOKS}/999999")

        with allure.step("Validate response status code"):
            assert response.status_code in [200, 404], \
                f"Expected 200 or 404 for invalid id behavior, but got {response.status_code}"
