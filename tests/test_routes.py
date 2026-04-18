from http import HTTPStatus


def test_health_check_returns_api_status(client):
    response = client.get("/")

    assert response.status_code == HTTPStatus.OK
    assert response.get_json() == {
        "message": "Flask API is running",
        "status": "success",
    }


def test_add_numbers_returns_sum(client):
    response = client.get("/add/10/20")

    assert response.status_code == HTTPStatus.OK
    assert response.get_json() == {
        "a": 10,
        "b": 20,
        "sum": 30,
        "status": "success",
    }


def test_add_numbers_supports_negative_values(client):
    response = client.get("/add/-5/3")

    assert response.status_code == HTTPStatus.OK
    assert response.get_json()["sum"] == -2


def test_add_numbers_rejects_non_integer_input(client):
    response = client.get("/add/abc/3")
    payload = response.get_json()

    assert response.status_code == HTTPStatus.NOT_FOUND
    assert payload["status"] == "error"
    assert payload["error"] == "Not Found"


def test_add_numbers_rejects_missing_operand(client):
    response = client.get("/add/10")
    payload = response.get_json()

    assert response.status_code == HTTPStatus.NOT_FOUND
    assert payload["status"] == "error"
    assert payload["error"] == "Not Found"
