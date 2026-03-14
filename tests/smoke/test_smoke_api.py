import allure
import pytest

from framework.api.api_endpoints import APIEndpoints
from framework.validation.response_validator import ResponseValidator


@allure.epic("Backend API Automation Framework")
@allure.feature("Smoke Tests")
@pytest.mark.smoke
@pytest.mark.api
class TestSmokeAPI:

    @allure.story("Books API smoke")
    @allure.title("Validate Books API smoke endpoint returns 200")
    def test_api_health(self, api_client):
        with allure.step("Send smoke GET request to Books endpoint"):
            response = api_client.get(APIEndpoints.BOOKS)

        with allure.step("Validate smoke response status code is 200"):
            ResponseValidator.validate_status_code(response, 200)