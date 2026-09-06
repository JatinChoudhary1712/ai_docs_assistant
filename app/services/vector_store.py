import faiss
import numpy as np


def create_index(embeddings):
    embeddings = np.array(embeddings).astype("float32")

    # Normalize embeddings
    faiss.normalize_L2(embeddings)

    dimension = embeddings.shape[1]

    # Inner Product on normalized vectors = Cosine Similarity
    index = faiss.IndexFlatIP(dimension)

    index.add(embeddings)

    return index


def search(index, query_embedding, top_k=3):
    query_vector = np.array([query_embedding]).astype("float32")

    # Normalize query
    faiss.normalize_L2(query_vector)

    scores, indices = index.search(query_vector, top_k)

    return scores, indices