from sentence_transformers import CrossEncoder

reranker = CrossEncoder("cross-encoder/ms-marco-MiniLM-L-6-v2")

question = "What is Django?"

documents = [
    "Django is a Python web framework.",
    "FastAPI is used to build APIs.",
    "Python is a programming language."
]

pairs = [
    [question, doc]
    for doc in documents
]

scores = reranker.predict(pairs)

for doc, score in zip(documents, scores):
    print("Score:", round(float(score), 4))
    print("Document:", doc)
    print()
    
