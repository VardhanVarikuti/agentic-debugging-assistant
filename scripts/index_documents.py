from sentence_transformers import SentenceTransformer
from app.ingestion.ingestor import ingest_source

import faiss
import numpy as np
import pickle
import os
import json

model = SentenceTransformer(
    "all-MiniLM-L6-v2",
    device="cpu"
)

documents = []

metadata = []

# Load config
with open("config/sources.json", "r") as f:
    config = json.load(f)

sources = config["sources"]

# Ingest sources
for source in sources:

    print(f"\nIngesting: {source['name']}")

    chunks = ingest_source(source)

    print(f"Chunks collected: {len(chunks)}")

    for item in chunks:

        documents.append(
            item["content"]
        )

        metadata.append(
            item["metadata"]
        )

print(f"\nTotal chunks: {len(documents)}")

# Batch embedding generation
all_embeddings = []

batch_size = 8

for i in range(0, len(documents), batch_size):

    batch = documents[i:i + batch_size]

    print(f"Embedding batch {i} -> {i+len(batch)}")

    embeddings = model.encode(
        batch,
        convert_to_numpy=True
    )

    all_embeddings.append(
        embeddings
    )

embeddings = np.vstack(
    all_embeddings
).astype(np.float32)

# Create FAISS index
dimension = embeddings.shape[1]

index = faiss.IndexFlatL2(dimension)

index.add(embeddings)

# Create vector_store directory
os.makedirs(
    "vector_store",
    exist_ok=True
)

# Save index
faiss.write_index(
    index,
    "vector_store/faiss_index.bin"
)

# Save documents
with open(
    "vector_store/documents.pkl",
    "wb"
) as f:

    pickle.dump(documents, f)

# Save metadata
with open(
    "vector_store/metadata.pkl",
    "wb"
) as f:

    pickle.dump(metadata, f)

print("\nDocumentation ingestion complete")