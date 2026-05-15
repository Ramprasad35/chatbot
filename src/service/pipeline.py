from src.extract import extract_text
from src.cleaner import clean_text
from src.chunker import chunk_text
from src.embeddings import create_embeddings


def process_document(file_path):

    raw_text = extract_text(file_path)

    cleaned_text = clean_text(raw_text)

    chunks = chunk_text(cleaned_text)

    embeddings = create_embeddings(chunks)

    return chunks, embeddings