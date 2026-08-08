from app.rag.vector_store.chroma_store import ChromaStore


class FactsheetRetriever:

    def __init__(self, top_k: int = 5):
        self.top_k = top_k
        self.store = ChromaStore()

    def retrieve(self, query: str):
        """
        Retrieve the most relevant chunks from ChromaDB.
        """

        results = self.store.search(
            query=query,
            top_k=self.top_k
        )

        retrieved_chunks = []

        documents = results.get("documents", [[]])[0]
        metadatas = results.get("metadatas", [[]])[0]
        distances = results.get("distances", [[]])[0]

        for document, metadata, distance in zip(
            documents,
            metadatas,
            distances
        ):
            retrieved_chunks.append({
                "text": document,
                "page": metadata.get("page"),
                "fund": metadata.get("fund"),
                "distance": distance
            })

        return retrieved_chunks