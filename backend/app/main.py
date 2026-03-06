from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import shutil
import os

from app.extractor import extract_text_from_pdf
from app.clause_splitter import split_into_clauses
from app.risk_engine import analyze_risks

# RAG imports
from app.rag.chunker import chunk_text
from app.rag.embedder import embed_chunks
from app.rag.vector_store import FAISSVectorStore
from app.rag.qa_engine import answer_question

# Compliance imports
from app.charge_compliance import (
    classify_invoice_lines,
    extract_lease_supported_categories,
    evaluate_compliance,
    generate_compliance_summary
)

# --------------------------------------------------
# Create FastAPI app
# --------------------------------------------------

app = FastAPI(
    title="LeaseGuard AI",
    description="AI Lease Intelligence Platform",
    version="0.4.0"
)

# --------------------------------------------------
# Enable CORS
# --------------------------------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --------------------------------------------------
# RAG state (only for Q&A)
# --------------------------------------------------

rag_store = None

# --------------------------------------------------
# Health Check
# --------------------------------------------------

@app.get("/")
def health_check():
    return {
        "status": "running",
        "service": "LeaseGuard AI backend"
    }

# --------------------------------------------------
# MODULE 1 — Lease Risk Analysis
# --------------------------------------------------

@app.post("/analyze")
async def analyze_lease(file: UploadFile = File(...)):
    """
    Upload a lease and perform risk analysis.
    Also builds RAG index for Q&A.
    """

    temp_file_path = f"temp_{file.filename}"

    with open(temp_file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    try:
        # Extract lease text
        document_text = extract_text_from_pdf(temp_file_path)

        # Split clauses
        clauses = split_into_clauses(document_text)

        # Risk analysis
        analysis_result = analyze_risks(clauses, document_text)

        risks = analysis_result["risks"]
        risk_score = analysis_result["risk_score"]
        executive_summary = analysis_result.get("executive_summary", "")

        # Build RAG for Q&A
        global rag_store
        chunks = chunk_text(document_text)
        embeddings = embed_chunks(chunks)

        rag_store = FAISSVectorStore(dimension=embeddings.shape[1])
        rag_store.add(embeddings, chunks)

        return {
            "clauses_detected": len(clauses),
            "risks_detected": len(risks),
            "risk_score": risk_score,
            "executive_summary": executive_summary,
            "risks": risks
        }

    finally:
        if os.path.exists(temp_file_path):
            os.remove(temp_file_path)

# --------------------------------------------------
# MODULE 2 — Lease Q&A
# --------------------------------------------------

class QuestionRequest(BaseModel):
    question: str


@app.post("/ask")
def ask_lease_question(request: QuestionRequest):
    """
    Ask questions about previously analyzed lease.
    """

    if rag_store is None:
        return {"error": "Upload and analyze a lease first."}

    query_embedding = embed_chunks([request.question])
    retrieved_chunks = rag_store.search(query_embedding, top_k=3)

    result = answer_question(request.question, retrieved_chunks)

    return result

# --------------------------------------------------
# MODULE 3 — Charge Compliance Analyst
# --------------------------------------------------

@app.post("/compliance-analyze")
async def compliance_analyze(
    lease_file: UploadFile = File(...),
    invoice_file: UploadFile = File(...)
):
    """
    Upload BOTH lease and invoice.
    Performs independent compliance analysis.
    """

    lease_temp_path = f"temp_lease_{lease_file.filename}"
    invoice_temp_path = f"temp_invoice_{invoice_file.filename}"

    with open(lease_temp_path, "wb") as buffer:
        shutil.copyfileobj(lease_file.file, buffer)

    with open(invoice_temp_path, "wb") as buffer:
        shutil.copyfileobj(invoice_file.file, buffer)

    try:
        # 1️⃣ Extract lease text
        lease_text = extract_text_from_pdf(lease_temp_path)
        lease_clauses = split_into_clauses(lease_text)

        # 2️⃣ Extract invoice text
        invoice_text = extract_text_from_pdf(invoice_temp_path)

        # 3️⃣ Classify invoice lines (Hybrid strategy)
        classified_lines = classify_invoice_lines(invoice_text)

        # 4️⃣ Extract supported lease categories
        supported_categories = extract_lease_supported_categories(
            lease_clauses
        )

        # 5️⃣ Evaluate compliance
        compliance_result = evaluate_compliance(
            classified_lines,
            supported_categories
        )

        # 6️⃣ Generate summary
        summary = generate_compliance_summary(compliance_result)

        return {
            "classified_lines": classified_lines,
            "supported_categories": supported_categories,
            "allowed": compliance_result["allowed"],
            "not_allowed": compliance_result["not_allowed"],
            "compliance_score": compliance_result["compliance_score"],
            "summary": summary
        }

    finally:
        if os.path.exists(lease_temp_path):
            os.remove(lease_temp_path)

        if os.path.exists(invoice_temp_path):
            os.remove(invoice_temp_path)
