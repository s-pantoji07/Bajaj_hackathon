from app.rag.retrieval.retriever import FactsheetRetriever


retriever = FactsheetRetriever(top_k=5)


def rag_node(state):

    query = state["user_message"]

    retrieved_docs = retriever.retrieve(query)

    context_parts = []

    for doc in retrieved_docs:

        context_parts.append(
            f"""
Source: Factsheet
Page: {doc.get("page")}
Fund: {doc.get("fund")}

Content:
{doc.get("text")}
"""
        )

    context = "\n\n---\n\n".join(context_parts)

    return {
        "retrieved_docs": retrieved_docs,
        "context": context
    }