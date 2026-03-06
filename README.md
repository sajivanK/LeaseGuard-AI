

---

# 📄 README.md (Copy Everything Below)


  # LeaseGuard AI
  
  AI-powered lease intelligence platform built during the **Propel Sprint Hackathon (2nd Place – Solo Category)**.
  
  LeaseGuard AI automates lease analysis using artificial intelligence to detect contractual risks, validate invoice compliance, and answer questions directly from lease documents.
  
  The system combines **LLM reasoning, rule-based analysis, and Retrieval-Augmented Generation (RAG)** to provide intelligent contract insights.

---

# Problem

Commercial lease agreements are long, complex, and filled with legal language.  
Manual review is time-consuming and prone to human error.

Common challenges include:

- Hidden contractual risks
- Missing or restrictive clauses
- Invoice charges not supported by lease terms
- Slow lease review processes
- Lack of real-time risk visibility

LeaseGuard AI solves these problems using AI-driven analysis.

---

# Solution

LeaseGuard AI provides three AI-powered modules:

1. **Lease Risk Analyst**
2. **Charge Compliance Analyst**
3. **Lease Q&A (RAG System)**

These modules automate lease intelligence and reduce manual contract analysis.

---

# Features

## 1️⃣ Lease Risk Analysis

Automatically analyzes lease agreements to detect potential risks.

### Detects risks such as:

- Missing rent escalation clauses
- Missing late payment penalty clauses
- Long termination notice periods
- One-sided indemnification clauses
- Restrictive assignment or subletting clauses
- Excessive rent escalation

### Output

- Risk Score (0–100)
- Ranked Risk Drivers
- Executive Risk Summary

The risk engine combines **LLM verification, rule-based detection, and semantic AI analysis**.

---

## 2️⃣ Charge Compliance Analysis

Validates whether invoice charges are supported by lease terms.

### Process

1. Extract financial line items from invoice
2. Classify charge categories (Rent, CAM, Tax, Utilities, etc.)
3. Extract supported cost categories from lease
4. Compare invoice charges against lease permissions

### Output

- Allowed Charges
- Unsupported Charges
- Compliance Score
- Executive Compliance Summary

This helps detect **billing inconsistencies and financial leakage**.

---

## 3️⃣ Lease Q&A (RAG)

Allows users to ask questions about lease documents.

Example questions:

- "What is the termination notice period?"
- "Is CAM included in tenant obligations?"
- "What are the landlord maintenance responsibilities?"

### How it works

1. Lease document is split into semantic chunks
2. Each chunk is converted into vector embeddings
3. Relevant sections are retrieved using similarity search
4. AI generates answers using only retrieved lease content

This ensures **document-grounded answers and prevents hallucination**.

---

# System Architecture

LeaseGuard AI uses a hybrid AI architecture.

### Backend

- FastAPI
- Python

### AI Components

- Large Language Models (LLMs)
- Semantic contract analysis
- Hybrid rule-based detection
- Retrieval-Augmented Generation (RAG)

### Vector Search

- FAISS vector database
- Embedding-based similarity search

### Frontend

- React
- TailwindCSS

---

# Demo Workflow

### Risk Analysis

Upload lease → System analyzes contract → Risk score generated

### Compliance Analysis

Upload lease + invoice → System validates charges → Compliance score generated

### Lease Q&A

Ask question → RAG retrieves relevant clauses → AI generates grounded answer




---

# Installation

## Backend

```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload
````

Backend runs on:

```
http://127.0.0.1:8000
```

---

## Frontend

```bash
cd frontend
npm install
npm run dev
```

Frontend runs on:

```
http://localhost:5173
```

---

# Hackathon Achievement

🏆 **2nd Place – Propel Sprint Hackathon (Solo Category)**

LeaseGuard AI was developed as part of the **AI innovation sprint focused on PropTech solutions.**

---

# Future Improvements

Potential future enhancements:

* Multi-lease portfolio analysis
* Lease clause benchmarking
* Advanced financial modeling
* Fine-tuned legal language models
* Multi-tenant document processing
* Production-ready cloud deployment

---

# Author

**Sajivan Kunarethinam**

Data Science Student
AI & Machine Learning Enthusiast

---

# License

This project was created for educational and hackathon purposes.

```

