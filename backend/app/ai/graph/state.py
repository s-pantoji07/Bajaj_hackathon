
from typing import TypedDict, List, Dict, Optional


class GraphState(TypedDict, total=False):

    # User's question
    query: str

    # Customer ID
    customer_id: str

    # Customer profile
    customer: Optional[Dict]

    # Customer loans
    loans: List[Dict]

    # RAG retrieved chunks
    retrieved_chunks: List[Dict]

    # RAG context
    context: str

    # Final response
    answer: str

