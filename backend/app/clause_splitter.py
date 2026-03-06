
import re


# --------------------------------------------------
# LLM-assisted semantic clause classification (MVP)
# --------------------------------------------------

def llm_classify_clause(clause_text: str) -> str:
    """
    LLM-assisted semantic clause classification.

    For hackathon MVP:
    - This is a MOCK implementation
    - Always returns 'unknown'
    - Real LLM integration can replace this function
      without changing downstream logic

    Expected return values:
    termination | payment | escalation | late_fee | obligation | unknown
    """

    # 🔹 MOCK RESPONSE (safe for hackathon)
    # Replace with OpenAI / Azure call later
    return "unknown"


# --------------------------------------------------
# Clause splitter
# --------------------------------------------------

def split_into_clauses(document_text: str) -> list:
    """
    Splits extracted lease text into logical clauses.

    Hybrid approach (Hackathon-safe):
    - Rule-based detection FIRST (fast, deterministic)
    - LLM-assisted classification as FALLBACK (semantic)

    This design allows:
    - Consistency from rules
    - Generalization from LLM
    - Easy future upgrades
    """

    clauses = []

    # Rule-based clause keyword patterns (priority matters)
    clause_patterns = {
        "termination": r"(terminate|termination|notice)",
        "payment": r"(rent|payment|payable)",
        "late_fee": r"(late fee|penalty|interest)",
        "escalation": r"(escalation|increase|increment)",
        "obligation": r"(shall|must|required)"
    }

    # Split document into paragraph-like units
    paragraphs = [p for p in document_text.split("\n") if len(p.strip()) > 50]

    for para in paragraphs:
        para_lower = para.lower()
        detected_type = "unknown"

        # 1️⃣ Rule-based classification (deterministic)
        for clause_type, pattern in clause_patterns.items():
            if re.search(pattern, para_lower):
                detected_type = clause_type
                break

        # 2️⃣ LLM-assisted fallback (semantic)
        if detected_type == "unknown":
            detected_type = llm_classify_clause(para)

        # 3️⃣ Store result (only if classified)
        if detected_type != "unknown":
            clauses.append({
                "clause_type": detected_type.capitalize(),
                "text": para.strip()
            })

    return clauses