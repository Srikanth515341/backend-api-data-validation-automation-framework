import allure
import pytest

from framework.api.api_client import APIClient
from framework.api.api_endpoints import APIEndpoints
from framework.utils.data_loader import DataLoader
from framework.validation.response_validator import ResponseValidator


csv_test_data = DataLoader.load_csv("books_payloads.csv")
yaml_test_data = DataLoader.load_yaml("books_payloads.yaml")


@allure.epic("Backend API Automation Framework")
@allure.feature("Data-Driven API Testing")
@pytest.mark.api
@pytest.mark.regression
class TestDataDrivenAPI:

    @pytest.fixture(scope="class")
    def api_client(self):
        return APIClient()

    @allure.story("CSV driven book creation")
    @allure.title("Validate CSV-driven book creation request")
    @pytest.mark.parametrize("book_data", csv_test_data)
    def test_create_book_from_csv(self, api_client, book_data):
        payload = {
            "id": int(book_data["id"]),
            "title": str(book_data["title"]),
            "description": str(book_data["description"]),
            "pageCount": int(book_data["pageCount"]),
            "excerpt": str(book_data["excerpt"]),
            "publishDate": str(book_data["publishDate"])
        }

        with allure.step("Send POST request using CSV-driven payload"):
            response = api_client.post(APIEndpoints.BOOKS, payload)

        with allure.step("Validate response status code"):
            ResponseValidator.validate_status_code(response, 200)

        with allure.step("Validate response payload fields"):
            response_json = response.json()
            ResponseValidator.validate_field_value(response_json, "id", payload["id"])
            ResponseValidator.validate_field_value(response_json, "title", payload["title"])
            ResponseValidator.validate_field_value(response_json, "description", payload["description"])
            ResponseValidator.validate_field_value(response_json, "pageCount", payload["pageCount"])
            ResponseValidator.validate_field_value(response_json, "excerpt", payload["excerpt"])

    @allure.story("YAML driven book creation")
    @allure.title("Validate YAML-driven book creation request")
    @pytest.mark.parametrize("book_data", yaml_test_data)
    def test_create_book_from_yaml(self, api_client, book_data):
        payload = {
            "id": int(book_data["id"]),
            "title": str(book_data["title"]),
            "description": str(book_data["description"]),
            "pageCount": int(book_data["pageCount"]),
            "excerpt": str(book_data["excerpt"]),
            "publishDate": str(book_data["publishDate"])
        }

        with allure.step("Send POST request using YAML-driven payload"):
            response = api_client.post(APIEndpoints.BOOKS, payload)

        with allure.step("Validate response status code"):
            ResponseValidator.validate_status_code(response, 200)

        with allure.step("Validate response payload fields"):
            response_json = response.json()
            ResponseValidator.validate_field_value(response_json, "id", payload["id"])
            ResponseValidator.validate_field_value(response_json, "title", payload["title"])
            ResponseValidator.validate_field_value(response_json, "description", payload["description"])
            ResponseValidator.validate_field_value(response_json, "pageCount", payload["pageCount"])
            ResponseValidator.validate_field_value(response_json, "excerpt", payload["excerpt"])
