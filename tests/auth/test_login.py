from src.auth_client import AuthClient
from src.users import ALICE


def test_login_as_regular_user():
    response = AuthClient().login(ALICE["email"], ALICE["password"])
    body = response.json()

    assert response.status_code == 200
    assert body["token_type"] == "bearer"
    assert isinstance(body["access_token"], str) and body["access_token"].strip()
    assert isinstance(body["refresh_token"], str) and body["refresh_token"].strip()


