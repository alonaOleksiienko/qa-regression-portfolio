from pydantic import BaseModel, Field
from typing import List

class Loan(BaseModel):
    id: str
    status: str
    borrower_name: str
    currency: str
    principal_amount: float

class LoansList(BaseModel):
    items: List[Loan] = Field(default_factory=list)
    count: int
