from src.service.pipeline import process_document
from src.vectordb.retrieve import search_similar_chunks
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

chunks,embeddings = process_document("data/CVxIM demo test 1.pptx")

results = search_similar_chunks(
    query = "what is this ppt about",
    model= model,
    chunks=chunks,
    embeddings = embeddings
)

for result in results:
    print(result["score"])
    print(result["chunk"])
    print("-" * 50)