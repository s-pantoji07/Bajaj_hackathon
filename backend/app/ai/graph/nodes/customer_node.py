
from app.ai.graph.state import GraphState
from app.ai.tools.customer_context import get_customer_context


def customer_node(state: GraphState):

    customer_id = state.get("customer_id")

    if not customer_id:

        return {
            "customer": None,
            "loans": []
        }

    customer_context = get_customer_context(
        customer_id
    )

    if not customer_context:

        return {
            "customer": None,
            "loans": []
        }

    return {
        "customer": customer_context["customer"],
        "loans": customer_context["loans"]
    }

