from typing import Any, Dict
from .base_client import BaseClient

class LoansClient(BaseClient):
    def create(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        resp = self.request("POST", "/loans", json=payload)
        assert resp.status_code == 201, f"Create loan failed: {resp.status_code} {resp.text}"
        return resp.json()

    def get(self, loan_id: str) -> Dict[str, Any]:
        resp = self.request("GET", f"/loans/{loan_id}")
        assert resp.status_code == 200, f"Get loan failed: {resp.status_code} {resp.text}"
        return resp.json()

    def update(self, loan_id: str, payload: Dict[str, Any]) -> Dict[str, Any]:
        resp = self.request("PUT", f"/loans/{loan_id}", json=payload)
        assert resp.status_code == 200, f"Update loan failed: {resp.status_code} {resp.text}"
        return resp.json()

    def list(self, limit: int = 20) -> Dict[str, Any]:
        resp = self.request("GET", "/loans", params={"limit": limit})
        assert resp.status_code == 200, f"List loans failed: {resp.status_code} {resp.text}"
        return resp.json()
