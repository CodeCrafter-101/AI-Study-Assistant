import pickle
import faiss
import os

def load_vector_store():

    if not os.path.exists("data/index.faiss"):

        return None, None

    index = faiss.read_index(
        "data/index.faiss"
    )

    with open(
        "data/chunks.pkl",
        "rb"
    ) as file:

        chunks = pickle.load(file)

    return index, chunks


def save_vector_store(index, chunks):

    faiss.write_index(
        index,
        "data/index.faiss"
    )

    with open(
        "data/chunks.pkl",
        "wb"
    ) as file:

        pickle.dump(
            chunks,
            file
        )