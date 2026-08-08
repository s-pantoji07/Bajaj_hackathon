from app.ai.graph.state import GraphState
from app.rag.retrieval.retriever import FactsheetRetriever


retriever = FactsheetRetriever(top_k=5)


def retrieve_node(state: GraphState):

    query = state["query"]

    results = retriever.retrieve(query)

    context_parts = []

    for item in results:

        context_parts.append(
            f"""
Page: {item.get("page")}
Fund: {item.get("fund")}

{item.get("text")}
""".strip()
        )

    context = "\n\n---\n\n".join(context_parts)

    return {
        "retrieved_chunks": results,
        "context": context
    }