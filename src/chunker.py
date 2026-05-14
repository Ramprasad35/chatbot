from nltk.tokenize import sent_tokenize
def chunk_text(text,chunk_size=5,overlap=2):
    sentences = sent_tokenize(text)
    chunks = []
    step = chunk_size - overlap
    for i in range(0,len(sentences),step):
        chunk = " ".join(sentences[i:i+ chunk_size])
        chunks.append(chunk)
    return chunks