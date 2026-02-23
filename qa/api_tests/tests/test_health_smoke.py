import pytest
import requests
from qa.api_tests.config import settings

@pytest.mark.smoke
def test_health():
    r = requests.get(f"{settings.base_url}/health", timeout=settings.timeout)
    assert r.status_code == 200
    assert r.json()["status"] == "ok"
