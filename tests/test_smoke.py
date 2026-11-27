from src.api_client import ApiClient


def test_health_check_returns_200():
    response = ApiClient().request("GET", "/api/health")

    assert response.status_code == 200