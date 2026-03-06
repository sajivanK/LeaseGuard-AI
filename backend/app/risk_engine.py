import re
import json
from app.llm_client import call_llm

# --------------------------------------------------
# Risk Weights
# --------------------------------------------------

RISK_WEIGHTS = {
    "Missing Late Payment Penalty Clause": 10,
    "Missing Rent Escalation Clause": 15,
    "Unusually Long Termination Notice Period": 20,
    "One-Sided Indemnification": 10,
    "Restrictive Assignment and Subletting": 10
}

# --------------------------------------------------
# Base explanations
# --------------------------------------------------

BASE_EXPLANATIONS = {
    "missing_late_fee": (
        "Late payment penalty clauses are commonly included in lease agreements "
        "to encourage timely rent payments. The absence of such a clause may "
        "increase the risk of delayed payments."
    ),
    "missing_escalation": (
        "Rent escalation clauses are typically included in long-term lease "
        "agreements to account for inflation or market changes."
    ),
    "long_termination": (
        "The lease specifies a termination notice period that exceeds "
        "commonly observed standards, potentially reducing flexibility."
    )
}

# --------------------------------------------------
# Safe JSON extractor
# --------------------------------------------------

def extract_json(text: str) -> list:
    try:
        start = text.index("[")
        end = text.rindex("]") + 1
        return json.loads(text[start:end])
    except Exception:
        return []

# --------------------------------------------------
# LLM YES/NO verification
# --------------------------------------------------

def llm_verify_clause(document_text: str, clause_type: str) -> bool:
    prompt = f"""
Does the following commercial lease contain a {clause_type} clause?

Answer ONLY YES or NO.

Lease:
\"\"\"{document_text}\"\"\"
"""
    try:
        response = call_llm(prompt).strip().upper()
        return response.startswith("YES")
    except:
        return False
    

# --------------------------------------------------
# LLM Explanation Rewriter
# --------------------------------------------------

def llm_generate_explanation(base_explanation: str) -> str:
    prompt = f"""
Rewrite the following explanation in clear, professional, neutral language.

Rules:
- Do NOT provide legal advice
- Do NOT introduce new risks
- Do NOT change the meaning

Explanation:
\"\"\"{base_explanation}\"\"\"
"""
    try:
        return call_llm(prompt).strip()
    except:
        return base_explanation


# --------------------------------------------------
# LLM exploratory risk detection
# --------------------------------------------------

def llm_detect_risks(document_text: str) -> list:
    prompt = f"""
You are reviewing a commercial lease agreement.

Identify up to 3 potential contractual risk indicators.

Rules:
- Do NOT mention missing clause checks.
- Focus on one-sided, restrictive, or excessive terms.
- Be conservative.

Return JSON only:

[
  {{
    "risk": "<short title>",
    "explanation": "<neutral explanation>"
  }}
]

Lease:
\"\"\"{document_text}\"\"\"
"""
    try:
        raw = call_llm(prompt)
        return extract_json(raw)
    except Exception:
        return []

# --------------------------------------------------
# Risk Scoring Engine
# --------------------------------------------------

def calculate_risk_score(risks: list) -> dict:
    total = 0
    drivers = []

    for r in risks:
        risk_name = r.get("risk")
        confidence = r.get("confidence", "Medium")

        base_weight = RISK_WEIGHTS.get(risk_name, 10)

        weight = base_weight if confidence == "High" else int(base_weight * 0.7)

        total += weight

        drivers.append({
            "risk": risk_name,
            "weight": weight,
            "confidence": confidence,
            "source": r.get("source")
        })

    drivers.sort(key=lambda x: x["weight"], reverse=True)

    final_score = min(total, 100)

    if final_score >= 70:
        level = "High"
    elif final_score >= 40:
        level = "Medium"
    else:
        level = "Low"

    return {
        "score": final_score,
        "risk_level": level,
        "drivers": drivers
    }

# --------------------------------------------------
# Executive Summary
# --------------------------------------------------

def generate_executive_summary(risks: list, risk_score: dict) -> str:
    prompt = f"""
Generate a concise executive summary.

Risk Score: {risk_score["score"]}/100
Risk Level: {risk_score["risk_level"]}
Top Risks: {[r["risk"] for r in risks[:3]]}

Do NOT provide legal advice.
"""
    try:
        return call_llm(prompt).strip()
    except:
        return "The lease presents moderate contractual risk requiring review."

# --------------------------------------------------
# Main Risk Analysis
# --------------------------------------------------

def analyze_risks(clauses: list, document_text: str) -> dict:

    risks = []

    # --------------------------------------------------
    # LLM-Verified Missing Clause Checks
    # --------------------------------------------------

    has_escalation = llm_verify_clause(document_text, "rent escalation")
    has_late_fee = llm_verify_clause(document_text, "late payment penalty")

    if not has_escalation:
        risks.append({
            "risk": "Missing Rent Escalation Clause",
            "confidence": "High",
            "source": "LLM-Verified",
            "explanation": llm_generate_explanation(
                                BASE_EXPLANATIONS["missing_escalation"]
                            ),
            "tag": "AI Suggestion – Requires Legal Review"
        })

    if not has_late_fee:
        risks.append({
            "risk": "Missing Late Payment Penalty Clause",
            "confidence": "High",
            "source": "LLM-Verified",
            "explanation": llm_generate_explanation(BASE_EXPLANATIONS["missing_late_fee"]),
            "tag": "AI Suggestion – Requires Legal Review"
        })

    # --------------------------------------------------
    # Deterministic Numeric Risk Detection
    # --------------------------------------------------

    for clause in clauses:
        text = clause["text"].lower()

        if "termination" in text:
            matches = re.findall(r"\(?(\d+)\)?\s*(day|days)", text)
            for m in matches:
                days = int(m[0])
                if days > 120:
                    risks.append({
                        "risk": "Unusually Long Termination Notice Period",
                        "confidence": "High",
                        "source": "Rule-based",
                        "explanation": llm_generate_explanation(BASE_EXPLANATIONS["long_termination"]),
                        "tag": "AI Suggestion – Requires Legal Review"
                    })
                    break

    # --------------------------------------------------
    # LLM Exploratory Risks
    # --------------------------------------------------

    llm_risks = llm_detect_risks(document_text)

    for r in llm_risks:
        risks.append({
            "risk": r.get("risk", "Potential Contractual Risk"),
            "confidence": "Medium",
            "source": "LLM-detected",
            "explanation": r.get("explanation", ""),
            "tag": "AI Insight – Review Recommended"
        })

    # --------------------------------------------------
    # Scoring + Summary
    # --------------------------------------------------

    risk_score = calculate_risk_score(risks)
    executive_summary = generate_executive_summary(risks, risk_score)

    return {
        "risks": risks,
        "risk_score": risk_score,
        "executive_summary": executive_summary
    }
