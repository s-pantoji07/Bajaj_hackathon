from app.ai.graph.graph import graph


question = "What mutual funds are available?"


result = graph.invoke({
    "user_message": question
})


print("\n==============================")
print("QUESTION")
print("==============================")
print(question)

print("\n==============================")
print("ANSWER")
print("==============================")
print(result["response"])

print("\n==============================")
print("RETRIEVED DOCUMENTS")
print("==============================")

for doc in result.get("retrieved_docs", []):

    print(
        f"""
Page: {doc.get("page")}
Fund: {doc.get("fund")}
Distance: {doc.get("distance")}
Text: {doc.get("text")[:300]}...
"""
    )