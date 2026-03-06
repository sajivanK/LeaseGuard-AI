from app.rag.embedder import embed_chunks
from app.rag.vector_store import FAISSVectorStore

chunks = [
    "The tenant shall pay rent on or before the 5th day of each month.",
    "Either party may terminate this agreement by providing 240 days notice.",
    "The landlord is responsible for structural maintenance."
]

embeddings = embed_chunks(chunks)

store = FAISSVectorStore(dimension=embeddings.shape[1])
store.add(embeddings, chunks)

query = "How much notice is required to terminate the lease?"
query_embedding = embed_chunks([query])

results = store.search(query_embedding, top_k=2)

print("Retrieved chunks:")
for r in results:
    print("-", r)