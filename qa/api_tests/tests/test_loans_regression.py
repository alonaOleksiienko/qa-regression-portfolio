import pytest
from qa.api_tests.schemas.loan import LoansList

@pytest.mark.regression
def test_list_loans_contract(admin):
    data = admin.list(limit=10)
    LoansList.model_validate(data)

@pytest.mark.regression
def test_viewer_cannot_create(viewer):
    resp = viewer.request("POST", "/loans", json={
        "borrower_name": "Should Fail",
        "currency": "USD",
        "principal_amount": 1
    })
    assert resp.status_code == 403

@pytest.mark.regression
def test_validation_invalid_currency(admin):
    resp = admin.request("POST", "/loans", json={
        "borrower_name": "Bad Currency",
        "currency": "UAH",
        "principal_amount": 100
    })
    assert resp.status_code in (400, 422)

@pytest.mark.regression
def test_update_loan(admin):
    created = admin.create({
        "borrower_name": "Borrower A",
        "currency": "USD",
        "principal_amount": 500000
    })
    loan_id = created["id"]

    updated = admin.update(loan_id, {"borrower_name": "Borrower A Updated"})
    assert updated["borrower_name"] == "Borrower A Updated"
