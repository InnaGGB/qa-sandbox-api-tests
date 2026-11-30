from src.auth_client import AuthClient
from src.users import ALICE


def test_login_as_regular_user():
    response = AuthClient().login(ALICE["email"], ALICE["password"])
    body = response.json()

    assert response.status_code == 200
    assert body["token_type"] == "bearer"
    assert isinstance(body["access_token"], str) and body["access_token"].strip()
    assert isinstance(body["refresh_token"], str) and body["refresh_token"].strip()


def test_login_with_wrong_password_returns_401():
    response = AuthClient().login(ALICE["email"], "qwerty12345")
    body = response.json()

    assert response.status_code == 401
    assert body["error_code"] == "UNAUTHORIZED"
    assert "access_token" not in body
    assert "refresh_token" not in body
