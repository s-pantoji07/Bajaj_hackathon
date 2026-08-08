
from pathlib import Path
import json


# ============================================================
# File Paths
# ============================================================

BASE_DIR = Path(__file__).resolve().parents[4]

CUSTOMERS_FILE = (
    BASE_DIR
    / "data"
    / "storage"
    / "customers.json"
)

LOANS_FILE = (
    BASE_DIR
    / "data"
    / "storage"
    / "loans.json"
)


# ============================================================
# Load JSON
# ============================================================

def load_json_file(file_path: Path):

    if not file_path.exists():
        raise FileNotFoundError(
            f"Data file not found: {file_path}"
        )

    with open(
        file_path,
        "r",
        encoding="utf-8"
    ) as file:

        return json.load(file)


# ============================================================
# Customer
# ============================================================

def get_customer(customer_id: str):

    customers = load_json_file(
        CUSTOMERS_FILE
    )

    for customer in customers:

        if str(customer.get("customer_id")) == str(customer_id):

            return customer

    return None


# ============================================================
# Loans
# ============================================================

def get_customer_loans(customer_id: str):

    loans = load_json_file(
        LOANS_FILE
    )

    customer_loans = []

    for loan in loans:

        if str(loan.get("customer_id")) == str(customer_id):

            customer_loans.append(loan)

    return customer_loans


# ============================================================
# Complete Customer Context
# ============================================================

def get_customer_context(customer_id: str):

    customer = get_customer(customer_id)

    if not customer:

        return None

    loans = get_customer_loans(
        customer_id
    )

    return {
        "customer": customer,
        "loans": loans
    }

