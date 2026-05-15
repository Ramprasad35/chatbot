from main import process_document 
chunks , embeddings = process_document("data/CVxIM demo test 1.pptx")
print(len(chunks))
print(len(embeddings))
print(chunks[0])