from pathlib import Path
import json

from fastapi import APIRouter, Depends, HTTPException

from app.api.dependencies import get_current_user


router = APIRouter(
    prefix="/customer",
    tags=["Customer"]
)


# Project root:
# E:\Bajaj\_Hackathon
BASE_DIR = Path(__file__).resolve().parents[4]

CUSTOMER_FILE = BASE_DIR / "data" / "storage" / "customers.json"


def load_customers():

    if not CUSTOMER_FILE.exists():
        raise HTTPException(
            status_code=500,
            detail=f"Customer file not found: {CUSTOMER_FILE}"
        )

    try:
        with open(
            CUSTOMER_FILE,
            "r",
            encoding="utf-8"
        ) as file:
            data = json.load(file)

    except json.JSONDecodeError:
        raise HTTPException(
            status_code=500,
            detail="customer.json contains invalid JSON"
        )

    if isinstance(data, dict):
        return [data]

    return data


@router.get("/me")
async def get_my_customer(
    current_user: dict = Depends(get_current_user)
):

    customer_id = current_user.get("customer_id")

    if not customer_id:
        raise HTTPException(
            status_code=401,
            detail="Customer ID missing from authentication"
        )

    customers = load_customers()

    customer = next(
        (
            item
            for item in customers
            if str(item.get("customer_id")) == str(customer_id)
        ),
        None
    )

    if not customer:
        raise HTTPException(
            status_code=404,
            detail=f"No customer found for customer_id={customer_id}"
        )

    return customer