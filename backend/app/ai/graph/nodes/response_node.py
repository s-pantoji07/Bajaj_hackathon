
from app.ai.graph.state import GraphState
from app.ai.llm.groq_client import get_groq_llm


SYSTEM_PROMPT = """
You are Bajaj Finserv's conversational financial assistant.

You answer questions using the customer's information,
loan information, and approved Bajaj Finserv knowledge.

You must follow these rules:

1. Give concise and direct answers.

2. Use CUSTOMER INFORMATION when the question is about
   the customer's profile.

3. Use LOAN INFORMATION when the question is about the
   customer's loans, EMI, tenure, outstanding amount,
   loan status, loan type, interest, or repayment history.

4. Use KNOWLEDGE CONTEXT for Bajaj Finserv products,
   mutual funds, loan products, policies, features,
   and other factual information.

5. Never invent customer information.

6. Never invent loan information.

7. Never invent financial product information.

8. Do not mention ChromaDB, RAG, embeddings, retrieval,
   or internal implementation details.

9. If the required information is unavailable, say so.

10. Keep responses concise and customer-friendly.

11. Use bullet points when presenting multiple pieces
    of information.

12. When discussing mutual funds, use the exact fund
    names provided in the knowledge context.

13. Treat customer-specific information as authoritative.
"""


def response_node(state: GraphState):

    query = state.get(
        "query",
        ""
    )

    customer = state.get(
        "customer"
    )

    loans = state.get(
        "loans",
        []
    )

    context = state.get(
        "context",
        ""
    )


    # ========================================================
    # Customer Context
    # ========================================================

    if customer:

        customer_context = f"""
Customer ID: {customer.get("customer_id")}
Name: {customer.get("name")}
Age: {customer.get("age")}
Gender: {customer.get("gender")}
Employment Type: {customer.get("employment_type")}
Income: {customer.get("income")}
Pincode: {customer.get("pincode")}
App Score: {customer.get("app_score")}
"""

    else:

        customer_context = """
No customer information available.
"""


    # ========================================================
    # Loan Context
    # ========================================================

    if loans:

        loan_context_parts = []

        for index, loan in enumerate(loans, start=1):

            loan_context_parts.append(
                f"""
Loan {index}:

LAN: {loan.get("lan")}
Loan Type: {loan.get("loan_type")}
Type: {loan.get("type")}
Loan Amount: {loan.get("loan_amount")}
Interest Rate: {loan.get("interest")}
Tenure: {loan.get("tenure")}
Principal Amount: {loan.get("principal_amount")}
EMI Amount: {loan.get("emi_amount")}
Loan Status: {loan.get("loan_status")}
Disbursement Date: {loan.get("disbursement_date")}
DPD 30: {loan.get("dpd_30")}
DPD 90: {loan.get("dpd_90")}
"""
            )

        loan_context = "\n".join(
            loan_context_parts
        )

    else:

        loan_context = """
No loan information available.
"""


    # ========================================================
    # Final Prompt
    # ========================================================

    prompt = f"""
{SYSTEM_PROMPT}

==================================================
CUSTOMER INFORMATION
==================================================

{customer_context}

==================================================
CUSTOMER LOANS
==================================================

{loan_context}

==================================================
BAJAJ FINANCIAL KNOWLEDGE
==================================================

{context}

==================================================
USER QUESTION
==================================================

{query}

==================================================
ANSWER
==================================================
"""


    # ========================================================
    # Groq
    # ========================================================

    llm = get_groq_llm()

    response = llm.invoke(prompt)

    answer = response.content.strip()


    return {
        "answer": answer
    }

