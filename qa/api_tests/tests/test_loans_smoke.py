import pytest
from qa.api_tests.schemas.loan import Loan

@pytest.mark.smoke
def test_create_and_get_loan(admin):
    created = admin.create({
        "borrower_name": "ACME Corp",
        "currency": "USD",
        "principal_amount": 1000000
    })
    loan = Loan.model_validate(created)

    got = admin.get(loan.id)
    got_loan = Loan.model_validate(got)
    assert got_loan.id == loan.id
