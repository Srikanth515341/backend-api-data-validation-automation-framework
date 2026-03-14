import pytest
from framework.api.api_client import APIClient
from framework.utils.data_loader import DataLoader
from framework.utils.helpers import Helpers


@pytest.fixture(scope="session")
def api_client():
    return APIClient()


@pytest.fixture(scope="session")
def book_test_data():
    return DataLoader.load_json("books_payloads.json")


@pytest.fixture
def unique_book_payload(book_test_data):
    payload = book_test_data[0].copy()
    random_id = Helpers.generate_random_id()
    payload["id"] = random_id
    payload["title"] = f"Automation Testing Book {random_id}"
    return payload
