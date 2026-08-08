from app.rag.retrieval.retriever import FactsheetRetriever


def main():

    retriever = FactsheetRetriever(top_k=5)

    questions = [
        # # "What is the risk of the Small Cap Fund?",
        # "What is the NAV of the Small Cap Fund?",
        # # "What are the top industries in the Small Cap Fund?",
        # "What was the Small Cap Fund return over the last 6 months?",
        "What is the AUM of the Small Cap Fund?",
    ]

    for question in questions:

        print("\n" + "=" * 80)
        print("QUESTION:", question)
        print("=" * 80)

        results = retriever.retrieve(question)

        for i, result in enumerate(results, start=1):

            print(f"\n--- RESULT {i} ---")
            print("Distance:", result["distance"])
            print("Page:", result["page"])
            print("Fund:", result["fund"])
            print("Content:")
            print(result["text"][:500])


if __name__ == "__main__":
    main()