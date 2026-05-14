from src.embeddings import create_embeddings
chunks = [
      "AI is transforming the world.",
      "Python is popular for machine learning.",
      "RAG systems use embeddings."
]
embeddings = create_embeddings(chunks)
print(type(embeddings))
print(len(embeddings))
print(len(embeddings[0]))