from fastapi import FastAPI, HTTPException, Header, Depends
from pydantic import BaseModel, Field
from typing import Optional, Dict
import uuid

app = FastAPI(title="Private Credits & Syndicated Loans API (Demo)")

# ---- In-memory storage (for portfolio start) ----
DB: Dict[str, dict] = {}

# ---- Auth (very simple) ----
# Token format: "token:<role>"
# roles: admin | viewer
class LoginRequest(BaseModel):
    username: str
    password: str

class TokenResponse(BaseModel):
    access_token: str
    role: str

def get_role(authorization: Optional[str] = Header(default=None)) -> str:
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Missing/invalid Authorization header")
    token = authorization.replace("Bearer ", "").strip()
    if not token.startswith("token:"):
        raise HTTPException(status_code=401, detail="Invalid token")
    role = token.split("token:", 1)[1]
    if role not in ("admin", "viewer"):
        raise HTTPException(status_code=401, detail="Invalid role token")
    return role

# ---- Domain models ----
class LoanCreate(BaseModel):
    borrower_name: str = Field(min_length=2)
    currency: str = Field(pattern="^(USD|EUR|GBP)$")
    principal_amount: float = Field(gt=0)

class LoanUpdate(BaseModel):
    borrower_name: Optional[str] = Field(default=None, min_length=2)
    principal_amount: Optional[float] = Field(default=None, gt=0)

class Loan(BaseModel):
    id: str
    status: str
    borrower_name: str
    currency: str
    principal_amount: float

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/auth/login", response_model=TokenResponse)
def login(body: LoginRequest):
    # Demo rules:
    # admin/admin -> admin token
    # viewer/viewer -> viewer token
    if body.username == "admin" and body.password == "admin":
        return {"access_token": "token:admin", "role": "admin"}
    if body.username == "viewer" and body.password == "viewer":
        return {"access_token": "token:viewer", "role": "viewer"}
    raise HTTPException(status_code=401, detail="Invalid credentials")

@app.post("/loans", response_model=Loan, status_code=201)
def create_loan(body: LoanCreate, role: str = Depends(get_role)):
    if role != "admin":
        raise HTTPException(status_code=403, detail="Forbidden: admin role required")
    loan_id = str(uuid.uuid4())
    loan = {
        "id": loan_id,
        "status": "DRAFT",
        "borrower_name": body.borrower_name,
        "currency": body.currency,
        "principal_amount": body.principal_amount,
    }
    DB[loan_id] = loan
    return loan

@app.get("/loans/{loan_id}", response_model=Loan)
def get_loan(loan_id: str, role: str = Depends(get_role)):
    loan = DB.get(loan_id)
    if not loan:
        raise HTTPException(status_code=404, detail="Loan not found")
    return loan

@app.get("/loans")
def list_loans(limit: int = 20, role: str = Depends(get_role)):
    items = list(DB.values())[:limit]
    return {"items": items, "count": len(items)}

@app.put("/loans/{loan_id}", response_model=Loan)
def update_loan(loan_id: str, body: LoanUpdate, role: str = Depends(get_role)):
    if role != "admin":
        raise HTTPException(status_code=403, detail="Forbidden: admin role required")
    loan = DB.get(loan_id)
    if not loan:
        raise HTTPException(status_code=404, detail="Loan not found")
    if body.borrower_name is not None:
        loan["borrower_name"] = body.borrower_name
    if body.principal_amount is not None:
        loan["principal_amount"] = body.principal_amount
    DB[loan_id] = loan
    return loan
