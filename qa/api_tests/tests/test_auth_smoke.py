import pytest
from qa.api_tests.clients.auth_client import AuthClient

@pytest.mark.smoke
def test_admin_login(auth_client: AuthClient):
    token = auth_client.login("admin", "admin")
    assert token.startswith("token:")
