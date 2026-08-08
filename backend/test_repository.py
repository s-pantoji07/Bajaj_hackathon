from app.db.repositories.customer_repository import CustomerRepository
from app.db.repositories.loan_repository import LoanRepository


customer_repo = CustomerRepository()
loan_repo = LoanRepository()


customer = customer_repo.get_customer_by_mobile(
    "9625095466"
)

print("\nCUSTOMER")
print(customer)


if customer:
    customer_id = customer["customer_id"]

    loans = loan_repo.get_customer_loans(
        customer_id
    )

    active_loans = loan_repo.get_active_loans(
        customer_id
    )

    print("\nTOTAL LOANS:", len(loans))
    print("ACTIVE LOANS:", len(active_loans))

    print("\nLOANS:")
    for loan in loans:
        print(
            loan["lan"],
            "|",
            loan["loan_status"],
            "|",
            loan["emi_amount"],
        )