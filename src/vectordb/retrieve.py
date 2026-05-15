from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
def search_similar_chunks(query,model,chunks,embeddings):
    query_embedding = model.encode([query])
    
    similarities = cosine_similarity(query_embedding,embeddings)[0]

    top_indices = np.argsort(similarities)[::-1][:3]

    results = []

    for idx in top_indices:
        results.append({
            "chunk":chunks[idx],
            "score":float(similarities[idx])
        })

    return results
