from src.api_client import ApiClient


class AuthClient:
    def __init__(self, client: ApiClient | None = None):
        self.client = client or ApiClient()

    def login(self, email: str, password: str):
        return self.client.request(
            "POST", "/api/auth/login", json={"email": email, "password": password}
        )