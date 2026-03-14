import pytest
import responses
import requests


BASE_URL = "https://fakerestapi.azurewebsites.net/api/v1/Books"


@responses.activate
def test_mock_get_books_success():

    mocked_response = [
        {
            "id": 101,
            "title": "Mocked Book 1",
            "description": "Mocked description 1",
            "pageCount": 100,
            "excerpt": "Mocked excerpt 1",
            "publishDate": "2025-01-01T00:00:00Z"
        }
    ]

    responses.add(
        responses.GET,
        BASE_URL,
        json=mocked_response,
        status=200
    )

    response = requests.get(BASE_URL)

    assert response.status_code == 200
    assert response.json()[0]["title"] == "Mocked Book 1"


@responses.activate
def test_mock_service_unavailable():

    responses.add(
        responses.GET,
        BASE_URL,
        json={"error": "Service unavailable"},
        status=503
    )

    response = requests.get(BASE_URL)

    assert response.status_code == 503
    assert response.json()["error"] == "Service unavailable"


@responses.activate
def test_mock_bad_request():

    responses.add(
        responses.POST,
        BASE_URL,
        json={"error": "Invalid payload"},
        status=400
    )

    response = requests.post(BASE_URL, json={})

    assert response.status_code == 400


@responses.activate
def test_mock_timeout():

    def timeout_callback(request):
        raise requests.exceptions.Timeout("Mock timeout")

    responses.add_callback(
        responses.GET,
        BASE_URL,
        callback=timeout_callback
    )

    with pytest.raises(requests.exceptions.Timeout):
        requests.get(BASE_URL)
