import pytest
import os
import requests
import subprocess
import sys
import time
from pathlib import Path
from urllib.parse import urlparse

# Allow running tests from qa/api_tests directly (without manual PYTHONPATH).
REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from qa.api_tests.config import settings
from qa.api_tests.clients.auth_client import AuthClient
from qa.api_tests.clients.loans_client import LoansClient

@pytest.fixture(scope="session", autouse=True)
def ensure_local_api():
    # If BASE_URL is explicitly provided, assume caller manages the target API.
    if "BASE_URL" in os.environ:
        return

    parsed = urlparse(settings.base_url)
    host = parsed.hostname or "127.0.0.1"
    port = parsed.port or (443 if parsed.scheme == "https" else 80)
    if parsed.scheme != "http":
        raise RuntimeError(
            "Auto-started local API only supports http BASE_URL. "
            "Set BASE_URL explicitly to use another target."
        )

    proc = subprocess.Popen(
        [
            sys.executable,
            "-m",
            "uvicorn",
            "app.main:app",
            "--host",
            host,
            "--port",
            str(port),
        ],
        cwd=str(REPO_ROOT),
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )

    base = f"{parsed.scheme}://{host}:{port}"
    deadline = time.time() + 15
    while time.time() < deadline:
        try:
            resp = requests.get(f"{base}/health", timeout=1.5)
            if resp.status_code == 200:
                break
        except requests.RequestException:
            pass
        time.sleep(0.2)
    else:
        proc.terminate()
        raise RuntimeError(f"Local API did not become ready at {base}")

    yield

    proc.terminate()
    try:
        proc.wait(timeout=5)
    except subprocess.TimeoutExpired:
        proc.kill()

@pytest.fixture(scope="session")
def auth_client():
    return AuthClient(settings.base_url, timeout=settings.timeout)

@pytest.fixture(scope="session")
def loans_client():
    return LoansClient(settings.base_url, timeout=settings.timeout)

@pytest.fixture(scope="session")
def admin_token(auth_client: AuthClient):
    return auth_client.login(settings.admin_user, settings.admin_pass)

@pytest.fixture(scope="session")
def viewer_token(auth_client: AuthClient):
    return auth_client.login(settings.viewer_user, settings.viewer_pass)

@pytest.fixture(scope="function")
def admin(loans_client: LoansClient, admin_token: str):
    loans_client.set_bearer(admin_token)
    return loans_client

@pytest.fixture(scope="function")
def viewer(loans_client: LoansClient, viewer_token: str):
    loans_client.set_bearer(viewer_token)
    return loans_client
