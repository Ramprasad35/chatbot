import uuid
def prepare_points(chunks,embeddings,source_file):
    points = []
    for idx ,(chunk,embedding) in enumerate (zip(chunks,embeddings)):
        point = {
            "id": str(uuid.uuid4()),
            "vector":embedding.tolist(),
            "payload":{
                "text":chunk,
                "source_file":source_file,
                "chunk_id":idx
            }
        }
        points.append(point)

    return points