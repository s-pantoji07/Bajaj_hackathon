
from langgraph.graph import StateGraph, START, END

from app.ai.graph.state import GraphState

from app.ai.graph.nodes.customer_node import customer_node
from app.ai.graph.nodes.retrieval_node import retrieve_node
from app.ai.graph.nodes.response_node import response_node


def build_graph():

    graph = StateGraph(
        GraphState
    )

    # --------------------------------------------------------
    # Nodes
    # --------------------------------------------------------

    graph.add_node(
        "customer",
        customer_node
    )

    graph.add_node(
        "retrieve",
        retrieve_node
    )

    graph.add_node(
        "respond",
        response_node
    )

    # --------------------------------------------------------
    # Flow
    # --------------------------------------------------------

    graph.add_edge(
        START,
        "customer"
    )

    graph.add_edge(
        "customer",
        "retrieve"
    )

    graph.add_edge(
        "retrieve",
        "respond"
    )

    graph.add_edge(
        "respond",
        END
    )

    return graph.compile()


graph = build_graph()

