import json
from pathlib import Path

import pandas as pd


# ---------------------------------------------------------
# Paths
# ---------------------------------------------------------

BASE_DIR = Path(__file__).resolve().parents[4]

CSV_PATH = BASE_DIR / "data" / "raw" / "Customer_Data_.csv"
STORAGE_DIR = BASE_DIR / "backend" / "app" / "data" / "storage"

CUSTOMERS_PATH = STORAGE_DIR / "customers.json"
LOANS_PATH = STORAGE_DIR / "loans.json"


# ---------------------------------------------------------
# Expected schema
# ---------------------------------------------------------

EXPECTED_COLUMNS = [
    "MobileNo",
    "Name",
    "Acquiring_channel",
    "Conversion_attribution",
    "Type",
    "LAN",
    "Loan_amount",
    "Interest",
    "Tenure",
    "Principal_amount",
    "Loan_type",
    "DPD_30",
    "DPD_90",
    "App_score",
    "Imputed_Income",
    "PIncode",
    "Loan_status",
    "Disbursement_date",
    "EMI_amount",
    "Age",
    "Gender",
    "Employment_type",
]


# ---------------------------------------------------------
# Helpers
# ---------------------------------------------------------

def clean_value(value):
    """Convert pandas NaN values to None."""
    if pd.isna(value):
        return None

    if hasattr(value, "item"):
        return value.item()

    return value


def write_json(path: Path, data: list):
    """Write records to a JSON file."""
    path.parent.mkdir(parents=True, exist_ok=True)

    with open(path, "w", encoding="utf-8") as file:
        json.dump(
            data,
            file,
            indent=2,
            ensure_ascii=False,
        )


# ---------------------------------------------------------
# Main ingestion
# ---------------------------------------------------------

def load_csv():
    print("=" * 60)
    print("Starting CSV ingestion")
    print("=" * 60)

    # Check CSV exists
    if not CSV_PATH.exists():
        raise FileNotFoundError(
            f"CSV file not found: {CSV_PATH}"
        )

    # Read CSV
    df = pd.read_csv(CSV_PATH)

    print(f"Rows found: {len(df)}")
    print(f"Columns found: {len(df.columns)}")

    # Validate columns
    missing_columns = [
        column
        for column in EXPECTED_COLUMNS
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing columns: {missing_columns}"
        )

    # Keep only expected columns
    df = df[EXPECTED_COLUMNS]

    customers = {}
    loans = []

    # -----------------------------------------------------
    # Transform rows
    # -----------------------------------------------------

    for _, row in df.iterrows():

        customer_id = str(clean_value(row["MobileNo"]))
        lan = str(clean_value(row["LAN"]))

        # -----------------------------
        # Customer
        # -----------------------------

        if customer_id not in customers:

            customers[customer_id] = {
                "customer_id": customer_id,
                "name": clean_value(row["Name"]),
                "age": clean_value(row["Age"]),
                "gender": clean_value(row["Gender"]),
                "employment_type": clean_value(
                    row["Employment_type"]
                ),
                "income": clean_value(
                    row["Imputed_Income"]
                ),
                "pincode": clean_value(row["PIncode"]),
                "app_score": clean_value(
                    row["App_score"]
                ),
            }

        # -----------------------------
        # Loan
        # -----------------------------

        loan = {
            "lan": lan,
            "customer_id": customer_id,

            "acquiring_channel": clean_value(
                row["Acquiring_channel"]
            ),

            "conversion_attribution": clean_value(
                row["Conversion_attribution"]
            ),

            "type": clean_value(row["Type"]),

            "loan_amount": clean_value(
                row["Loan_amount"]
            ),

            "interest": clean_value(
                row["Interest"]
            ),

            "tenure": clean_value(
                row["Tenure"]
            ),

            "principal_amount": clean_value(
                row["Principal_amount"]
            ),

            "loan_type": clean_value(
                row["Loan_type"]
            ),

            "dpd_30": clean_value(
                row["DPD_30"]
            ),

            "dpd_90": clean_value(
                row["DPD_90"]
            ),

            "loan_status": clean_value(
                row["Loan_status"]
            ),

            "disbursement_date": clean_value(
                row["Disbursement_date"]
            ),

            "emi_amount": clean_value(
                row["EMI_amount"]
            ),
        }

        loans.append(loan)

    customers_list = list(customers.values())

    # -----------------------------------------------------
    # Save
    # -----------------------------------------------------

    write_json(
        CUSTOMERS_PATH,
        customers_list,
    )

    write_json(
        LOANS_PATH,
        loans,
    )

    # -----------------------------------------------------
    # Summary
    # -----------------------------------------------------

    active_loans = sum(
        1
        for loan in loans
        if str(loan["loan_status"]).lower() == "active"
    )

    closed_loans = sum(
        1
        for loan in loans
        if str(loan["loan_status"]).lower() == "closed"
    )

    print()
    print("=" * 60)
    print("CSV ingestion completed")
    print("=" * 60)

    print(f"Rows processed : {len(df)}")
    print(f"Customers      : {len(customers_list)}")
    print(f"Loans          : {len(loans)}")
    print(f"Active loans   : {active_loans}")
    print(f"Closed loans   : {closed_loans}")

    print()
    print(f"Customers → {CUSTOMERS_PATH}")
    print(f"Loans     → {LOANS_PATH}")

    print("=" * 60)


if __name__ == "__main__":
    load_csv()