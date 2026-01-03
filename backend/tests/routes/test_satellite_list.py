from fastapi.testclient import TestClient

from src.main import app


client = TestClient(app)


def test_list_satellites_default_pagination():
    """
    Test listing satellites with default pagination parameters.

    Verifies:
    - Endpoint returns 200
    - Response has required pagination fields
    - items is a list
    """
    response = client.get("/v1/satellites")

    assert response.status_code == 200

    data = response.json()

    assert "total" in data
    assert "page" in data
    assert "page_size" in data
    assert "items" in data

    assert isinstance(data["total"], int)
    assert data["page"] == 1
    assert data["page_size"] == 10
    assert isinstance(data["items"], list)


def test_list_satellites_custom_pagination():
    """
    Test listing satellites with custom page and page_size.
    """
    response = client.get("/v1/satellites?page=1&page_size=2")

    assert response.status_code == 200

    data = response.json()

    assert data["page"] == 1
    assert data["page_size"] == 2
    assert isinstance(data["items"], list)
    assert len(data["items"]) <= 2


def test_list_satellites_second_page():
    """
    Test retrieving a second page of satellites.

    This test is resilient:
    - It only checks consistency, not exact counts
    """
    first_page = client.get("/v1/satellites?page=1&page_size=1").json()
    second_page = client.get("/v1/satellites?page=2&page_size=1").json()

    assert first_page["page"] == 1
    assert second_page["page"] == 2

    if first_page["total"] >= 2:
        assert first_page["items"][0]["id"] != second_page["items"][0]["id"]


def test_list_satellites_invalid_page():
    """
    Page must be >= 1
    """
    response = client.get("/v1/satellites?page=0")
    assert response.status_code == 422


def test_list_satellites_invalid_page_size():
    """
    Page size must be between 1 and 100
    """
    response = client.get("/v1/satellites?page_size=101")
    assert response.status_code == 422
