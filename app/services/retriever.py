from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
import pickle

model = SentenceTransformer("all-MiniLM-L6-v2")

index = faiss.read_index("vector_store/faiss_index.bin")

with open("vector_store/documents.pkl", "rb") as f:
    documents = pickle.load(f)

with open("vector_store/metadata.pkl", "rb") as f:
    metadata = pickle.load(f)

def retrieve_multi_query(queries, k=3):

    retrieved_docs = []

    for query in queries:

        query_embedding = np.array(
            model.encode([query]),
            dtype=np.float32
        )

        distances, indices = index.search(
            query_embedding,
            k
        )

        for idx in indices[0]:

            retrieved_docs.append({
                "content": documents[idx],
                "metadata": metadata[idx]
            })

    unique_docs = []

    seen = set()

    for doc in retrieved_docs:

        content = doc["content"]

        if content not in seen:
            seen.add(content)
            unique_docs.append(doc)

    return unique_docs


def rerank_docs(error_type, docs):

    scored_docs = []

    for doc in docs:

        content = doc["content"]

        score = 0

        if error_type.lower() in content.lower():
            score += 2

        if "fix" in content.lower():
            score += 1

        scored_docs.append((score, doc))

    scored_docs.sort(
        key=lambda x: x[0],
        reverse=True
    )

    return [doc for score, doc in scored_docs]


