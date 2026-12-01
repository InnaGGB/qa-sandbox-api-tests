from src.auth_client import AuthClient
from src.users import ALICE
import pytest


def test_login_as_regular_user():
    response = AuthClient().login(ALICE["email"], ALICE["password"])
    body = response.json()

    assert response.status_code == 200
    assert body["token_type"] == "bearer"
    assert isinstance(body["access_token"], str) and body["access_token"].strip()
    assert isinstance(body["refresh_token"], str) and body["refresh_token"].strip()


@pytest.mark.parametrize(
    "email, password",
    [
        pytest.param(ALICE["email"], "secret1", id="wrong_password_case"),
        pytest.param("second@example.com", "secret2", id="wrong_email_case"),
    ],
)
def test_login_with_wrong_creds_returns_401(email, password):
    response = AuthClient().login(email, password)
    body = response.json()

    assert response.status_code == 401
    assert body["error_code"] == "UNAUTHORIZED"
    assert "access_token" not in body
    assert "refresh_token" not in body
