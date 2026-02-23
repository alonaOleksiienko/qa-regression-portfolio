import requests
from typing import Any, Dict, Optional

class BaseClient:
    def __init__(self, base_url: str, timeout: int = 15):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.session = requests.Session()

    def set_bearer(self, token: str):
        self.session.headers.update({"Authorization": f"Bearer {token}"})

    def request(
        self,
        method: str,
        path: str,
        *,
        json: Optional[Dict[str, Any]] = None,
        params: Optional[Dict[str, Any]] = None,
    ):
        url = f"{self.base_url}/{path.lstrip('/')}"
        return self.session.request(method.upper(), url, json=json, params=params, timeout=self.timeout)
