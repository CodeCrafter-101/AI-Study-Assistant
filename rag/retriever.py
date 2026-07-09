import numpy as np

from rag.embeddings import model


def retrieve_chunks(query, index, chunks, top_k=3):

    query_embedding = model.encode([query])

    distances, indices = index.search(
        np.array(query_embedding, dtype="float32"),
        top_k
    )

    results = [chunks[i] for i in indices[0]]

    return results