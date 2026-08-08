import json
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parents[4]

LOANS_PATH = (
    BASE_DIR
    / "backend"
    / "app"
    / "data"
    / "storage"
    / "loans.json"
)


class LoanRepository:

    def _load_loans(self) -> list[dict]:
        with open(
            LOANS_PATH,
            "r",
            encoding="utf-8",
        ) as file:
            return json.load(file)

    def get_loan_by_lan(
        self,
        lan: str,
    ) -> dict | None:

        loans = self._load_loans()

        for loan in loans:
            if loan["lan"] == lan:
                return loan

        return None

    def get_customer_loans(
        self,
        customer_id: str,
    ) -> list[dict]:

        loans = self._load_loans()

        return [
            loan
            for loan in loans
            if loan["customer_id"] == customer_id
        ]

    def get_active_loans(
        self,
        customer_id: str,
    ) -> list[dict]:

        loans = self.get_customer_loans(customer_id)

        return [
            loan
            for loan in loans
            if str(
                loan.get("loan_status", "")
            ).lower() == "active"
        ]