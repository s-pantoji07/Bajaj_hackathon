from pathlib import Path
import json

from fastapi import APIRouter, Depends, HTTPException

from app.api.dependencies import get_current_user


router = APIRouter(
    prefix="/loan",
    tags=["Loan"]
)


BASE_DIR = Path(__file__).resolve().parents[4]

LOAN_FILE = BASE_DIR / "data" / "storage" / "loans.json"


def load_loans():

    if not LOAN_FILE.exists():
        raise HTTPException(
            status_code=500,
            detail=f"Loan file not found: {LOAN_FILE}"
        )

    try:
        with open(
            LOAN_FILE,
            "r",
            encoding="utf-8"
        ) as file:
            data = json.load(file)

    except json.JSONDecodeError:
        raise HTTPException(
            status_code=500,
            detail="loan.json contains invalid JSON"
        )

    if isinstance(data, dict):
        return [data]

    return data


@router.get("/me")
async def get_my_loans(
    current_user: dict = Depends(get_current_user)
):

    customer_id = current_user.get("customer_id")

    if not customer_id:
        raise HTTPException(
            status_code=401,
            detail="Customer ID missing from authentication"
        )

    loans = load_loans()

    customer_loans = [
        loan
        for loan in loans
        if str(loan.get("customer_id")) == str(customer_id)
    ]

    return {
        "customer_id": customer_id,
        "loans": customer_loans,
        "count": len(customer_loans)
    }