from src.chunker import chunk_text
sample_text = """
AI is transforming the world.
Python is popular for AI.
Machine learning is powerful.
Sentence transformers create embeddings.
Chunking improves retrieval quality.
RAG systems use vector databases.
"""

chunks = chunk_text(sample_text,chunk_size=2,overlap=1)
for i,chunk in enumerate(chunks):
    print(f"\nChunk{i+1}")
    print(chunk)