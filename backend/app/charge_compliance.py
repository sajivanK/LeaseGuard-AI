import re
from app.llm_client import call_llm

# --------------------------------------------------
# Cost Categories
# --------------------------------------------------

COST_CATEGORIES = {
    "base_rent": ["base rent", "monthly rent", "rent"],
    "cam": ["common area", "cam", "maintenance", "operating expenses"],
    "tax": ["tax", "property tax"],
    "utilities": ["electric", "water", "utility", "gas"],
    "repair": ["repair", "structural", "damage"],
    "admin_fee": ["administration", "management fee", "admin fee"]
}

VALID_CATEGORIES = list(COST_CATEGORIES.keys()) + ["other"]

# --------------------------------------------------
# Identify Financial Line (Generic)
# --------------------------------------------------

def is_financial_line(line: str) -> bool:
    """
    Determines if a line likely represents a billable charge.
    Looks for currency symbols or numeric amounts.
    """
    return bool(re.search(r"(\$|usd|lkr|€|£|\d{2,}\.\d{2}|\d{3,})", line.lower()))

# --------------------------------------------------
# Extract Invoice Line Items
# --------------------------------------------------

def extract_invoice_lines(invoice_text: str) -> list:
    lines = invoice_text.split("\n")

    cleaned_lines = []

    for line in lines:
        line = line.strip()

        if len(line) < 5:
            continue

        # Keep only financial lines
        if is_financial_line(line):
            cleaned_lines.append(line)

    return cleaned_lines

# --------------------------------------------------
# Keyword-based Classification
# --------------------------------------------------

def keyword_classify(line: str):
    line_lower = line.lower()

    for category, keywords in COST_CATEGORIES.items():
        for keyword in keywords:
            if keyword in line_lower:
                return category

    return None

# --------------------------------------------------
# LLM Fallback Classification
# --------------------------------------------------

def llm_classify_line(line: str):
    prompt = f"""
Categorize the following invoice line into one of these categories:

{VALID_CATEGORIES}

Return ONLY the category name.

Invoice Line:
\"\"\"{line}\"\"\"
"""

    try:
        response = call_llm(prompt).strip().lower()

        if response in VALID_CATEGORIES:
            return response
        else:
            return "other"
    except:
        return "other"

# --------------------------------------------------
# Hybrid Classification
# --------------------------------------------------

def classify_invoice_lines(invoice_text: str):
    lines = extract_invoice_lines(invoice_text)
    classified = []

    for line in lines:
        category = keyword_classify(line)

        # Fallback to LLM only if keyword fails
        if not category:
            category = llm_classify_line(line)

        classified.append({
            "line": line,
            "category": category
        })

    return classified

# --------------------------------------------------
# Extract Lease-Supported Categories
# --------------------------------------------------

def extract_lease_supported_categories(clauses: list):
    supported = set()

    for clause in clauses:
        text = clause["text"].lower()

        for category, keywords in COST_CATEGORIES.items():
            for keyword in keywords:
                if keyword in text:
                    supported.add(category)
                    break

    return list(supported)

# --------------------------------------------------
# Compliance Evaluation (Improved Logic)
# --------------------------------------------------

def evaluate_compliance(classified_lines, supported_categories):
    allowed = []
    not_allowed = []

    # Only evaluate financial categories (ignore "other")
    financial_items = [
        item for item in classified_lines
        if item["category"] != "other"
    ]

    for item in financial_items:
        if item["category"] in supported_categories:
            allowed.append(item)
        else:
            not_allowed.append(item)

    total = len(financial_items)

    if total == 0:
        compliance_score = 100
    else:
        compliance_score = int((len(allowed) / total) * 100)

    return {
        "allowed": allowed,
        "not_allowed": not_allowed,
        "compliance_score": compliance_score
    }

# --------------------------------------------------
# Executive Compliance Summary
# --------------------------------------------------

def generate_compliance_summary(result: dict):
    prompt = f"""
You are reviewing lease invoice compliance.

Compliance Score: {result["compliance_score"]}/100

Allowed Items:
{[item["line"] for item in result["allowed"]]}

Not Allowed Items:
{[item["line"] for item in result["not_allowed"]]}

Write a concise professional summary.
Do NOT provide legal advice.
"""

    try:
        return call_llm(prompt).strip()
    except:
        return "Invoice contains charges that may not be fully supported by lease terms."
