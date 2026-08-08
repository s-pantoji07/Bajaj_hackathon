import json
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parents[4]

CUSTOMERS_PATH = (
    BASE_DIR
    / "backend"
    / "app"
    / "data"
    / "storage"
    / "customers.json"
)


class CustomerRepository:

    def _load_customers(self) -> list[dict]:
        with open(
            CUSTOMERS_PATH,
            "r",
            encoding="utf-8",
        ) as file:
            return json.load(file)

    def get_customer(
        self,
        customer_id: str,
    ) -> dict | None:

        customers = self._load_customers()

        for customer in customers:
            if customer["customer_id"] == customer_id:
                return customer

        return None

    def get_customer_by_mobile(
        self,
        mobile: str,
    ) -> dict | None:

        return self.get_customer(str(mobile))