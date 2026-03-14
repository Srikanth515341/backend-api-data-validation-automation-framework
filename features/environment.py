from framework.api.api_client import APIClient
from framework.utils.data_loader import DataLoader
from framework.utils.helpers import Helpers


def before_all(context):
    context.api_client = APIClient()


def before_scenario(context, scenario):
    context.response = None
    context.book_payload = None


def generate_unique_book_payload():
    payload = DataLoader.load_json("books_payloads.json")[0].copy()
    random_id = Helpers.generate_random_id()
    payload["id"] = random_id
    payload["title"] = f"BDD Automation Testing Book {random_id}"
    return payload
