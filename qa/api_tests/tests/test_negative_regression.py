import pytest


@pytest.mark.regression
def test_login_with_invalid_credentials(auth_client):
    resp = auth_client.request(
        "POST",
        "/auth/login",
        json={"username": "admin", "password": "wrong-password"},
    )
    assert resp.status_code == 401


@pytest.mark.regression
def test_list_loans_without_token_is_unauthorized(loans_client):
    loans_client.session.headers.pop("Authorization", None)
    resp = loans_client.request("GET", "/loans")
    assert resp.status_code == 401


@pytest.mark.regression
def test_update_missing_loan_returns_not_found(admin):
    resp = admin.request(
        "PUT",
        "/loans/non-existent-loan-id",
        json={"borrower_name": "Updated Name"},
    )
    assert resp.status_code == 404
