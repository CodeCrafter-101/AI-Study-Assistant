from rag.parser import extract_text
from rag.chunker import chunk_text
from rag.embeddings import generate_embeddings
from rag.vector_store import create_vector_store
from rag.storage import save_vector_store


def process_document(file_path):

    text = extract_text(file_path)

    chunks = chunk_text(text)

    embeddings = generate_embeddings(chunks)

    index, stored_chunks = create_vector_store(
        chunks,
        embeddings
    )

    save_vector_store(
    index,
    stored_chunks
    )

    return index, stored_chunks