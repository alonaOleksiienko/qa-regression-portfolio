from .base_client import BaseClient

class AuthClient(BaseClient):
    def login(self, username: str, password: str) -> str:
        resp = self.request("POST", "/auth/login", json={"username": username, "password": password})
        assert resp.status_code == 200, f"Login failed: {resp.status_code} {resp.text}"
        token = resp.json().get("access_token")
        assert token, f"No token in response: {resp.json()}"
        return token
