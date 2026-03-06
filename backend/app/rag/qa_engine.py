from app.llm_client import call_llm

def answer_question(question: str, context_chunks: list) -> dict:
    """
    Answers a lease-related question using only retrieved context.
    Prevents hallucinations by restricting the answer source.
    """

    if not context_chunks:
        return {
            "answer": "The information is not specified in the lease.",
            "sources": []
        }

    context_text = "\n\n".join(context_chunks)

    prompt = f"""
You are an assistant answering questions strictly based on the provided lease text.

Rules:
- Use ONLY the provided context
- Do NOT guess or add external knowledge
- If the answer is not present, say: "Not specified in the lease."

Context:
\"\"\"{context_text}\"\"\"

Question:
{question}

Answer:
"""

    try:
        response = call_llm(prompt)

        # 🔴 CRITICAL SAFETY CHECK
        if response is None:
            return {
                "answer": "The information is not specified in the lease.",
                "sources": []
            }

        # Ensure response is a string
        answer_text = str(response).strip()

        if not answer_text:
            return {
                "answer": "The information is not specified in the lease.",
                "sources": []
            }

        return {
            "answer": answer_text,
            "sources": context_chunks
        }

    except Exception as e:
        print("Q&A ERROR:", e)
        return {
            "answer": "The information is not specified in the lease.",
            "sources": []
        }