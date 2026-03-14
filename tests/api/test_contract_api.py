import allure
import pytest

from framework.api.api_client import APIClient
from framework.api.api_endpoints import APIEndpoints
from framework.validation.response_validator import ResponseValidator
from framework.validation.schema_validator import SchemaValidator


@allure.epic("Backend API Automation Framework")
@allure.feature("API Contract Testing")
@pytest.mark.api
@pytest.mark.regression
class TestAPIContractValidation:

    @pytest.fixture(scope="class")
    def api_client(self):
        return APIClient()

    @allure.story("Books contract")
    @allure.title("Validate Books API response matches contract schema")
    def test_books_api_contract(self, api_client):
        with allure.step("Send GET request to fetch a single book"):
            response = api_client.get(f"{APIEndpoints.BOOKS}/1")

        with allure.step("Validate response status code is 200"):
            ResponseValidator.validate_status_code(response, 200)

        with allure.step("Validate book response matches schema contract"):
            SchemaValidator.validate_schema("book_schema.json", response.json())

    @allure.story("Authors contract")
    @allure.title("Validate Authors API response matches contract schema")
    def test_authors_api_contract(self, api_client):
        with allure.step("Send GET request to fetch a single author"):
            response = api_client.get(f"{APIEndpoints.AUTHORS}/1")

        with allure.step("Validate response status code is 200"):
            ResponseValidator.validate_status_code(response, 200)

        with allure.step("Validate author response matches schema contract"):
            SchemaValidator.validate_schema("authors_schema.json", response.json())

    @allure.story("Users contract")
    @allure.title("Validate Users API response matches contract schema")
    def test_users_api_contract(self, api_client):
        with allure.step("Send GET request to fetch a single user"):
            response = api_client.get(f"{APIEndpoints.USERS}/1")

        with allure.step("Validate response status code is 200"):
            ResponseValidator.validate_status_code(response, 200)

        with allure.step("Validate user response matches schema contract"):
            SchemaValidator.validate_schema("users_schema.json", response.json())
