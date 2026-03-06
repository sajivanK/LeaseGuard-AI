from app.rag.embedder import embed_chunks
from app.rag.vector_store import FAISSVectorStore
from app.rag.qa_engine import answer_question

chunks = [
    "The tenant shall pay rent on or before the 5th day of each month.",
    "Either party may terminate this agreement by providing 240 days notice.",
    "The landlord is responsible for structural maintenance."
]

embeddings = embed_chunks(chunks)

store = FAISSVectorStore(dimension=embeddings.shape[1])
store.add(embeddings, chunks)

question = "What is the termination notice period?"
query_embedding = embed_chunks([question])
retrieved = store.search(query_embedding, top_k=2)

result = answer_question(question, retrieved)

print("Answer:", result["answer"])
print("Sources:")
for s in result["sources"]:
    print("-", s)