from app.rag.embedder import embed_chunks

chunks = [
    "The tenant shall pay rent on or before the 5th day of each month.",
    "Either party may terminate this agreement with 240 days notice."
]

embeddings = embed_chunks(chunks)

print("Embedding shape:", embeddings.shape)
print("Sample vector (first 5 dims):", embeddings[0][:5])