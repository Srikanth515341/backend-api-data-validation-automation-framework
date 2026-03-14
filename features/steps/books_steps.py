from behave import given, when, then

from framework.api.api_endpoints import APIEndpoints
from framework.validation.response_validator import ResponseValidator
from framework.validation.schema_validator import SchemaValidator
from features.environment import generate_unique_book_payload


@given("the Books API endpoint is available")
def step_books_api_available(context):
    context.endpoint = APIEndpoints.BOOKS


@when("I send a GET request to fetch all books")
def step_get_all_books(context):
    context.response = context.api_client.get(context.endpoint)


@when("I send a GET request to fetch book with id 1")
def step_get_single_book(context):
    context.response = context.api_client.get(f"{context.endpoint}/1")


@when("I send a POST request to create a new book")
def step_create_book(context):
    context.book_payload = generate_unique_book_payload()
    context.response = context.api_client.post(context.endpoint, context.book_payload)


@then("the response status code should be 200")
def step_validate_status_code(context):
    ResponseValidator.validate_status_code(context.response, 200)


@then("the response should contain a non-empty list of books")
def step_validate_books_list(context):
    response_json = context.response.json()
    ResponseValidator.validate_list_response(response_json)


@then("the response should contain valid book details")
def step_validate_single_book(context):
    response_json = context.response.json()
    ResponseValidator.validate_response_not_empty(response_json)
    ResponseValidator.validate_key_exists(response_json, "id")
    ResponseValidator.validate_key_exists(response_json, "title")
    ResponseValidator.validate_key_exists(response_json, "description")
    ResponseValidator.validate_key_exists(response_json, "pageCount")
    ResponseValidator.validate_key_exists(response_json, "excerpt")
    ResponseValidator.validate_key_exists(response_json, "publishDate")
    SchemaValidator.validate_schema("book_schema.json", response_json)


@then("the created book response should match the request payload")
def step_validate_created_book(context):
    response_json = context.response.json()
    payload = context.book_payload

    ResponseValidator.validate_response_not_empty(response_json)
    ResponseValidator.validate_field_value(response_json, "id", payload["id"])
    ResponseValidator.validate_field_value(response_json, "title", payload["title"])
    ResponseValidator.validate_field_value(response_json, "description", payload["description"])
    ResponseValidator.validate_field_value(response_json, "pageCount", payload["pageCount"])
    ResponseValidator.validate_field_value(response_json, "excerpt", payload["excerpt"])

    expected_date = payload["publishDate"].replace(".000Z", "").replace("Z", "")
    actual_date = response_json["publishDate"].replace(".000Z", "").replace("Z", "")
    assert actual_date == expected_date, \
        f"Expected publishDate '{payload['publishDate']}', but got '{response_json['publishDate']}'"
