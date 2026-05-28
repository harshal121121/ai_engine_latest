# AI Engineering Analysis Platform

## Overview

AI Engineering Analysis Platform is an AI-powered software quality analysis system that performs intelligent repository analysis using:

* Coverage Reports
* Repository Source Code
* ChromaDB Vector Database
* Retrieval-Augmented Generation (RAG)
* Ollama Local LLM
* Incremental File Hash Caching

The platform automatically:

* Clones repositories
* Detects changed files
* Generates embeddings
* Stores vectors in ChromaDB
* Retrieves relevant repository context
* Performs AI-powered software quality analysis
* Generates structured engineering insights
* Sends results to backend APIs

---

# Architecture

```text
Coverage JSON
      ↓
AI Engine
      ↓
Git Repository Clone / Pull
      ↓
Incremental File Scanner
      ↓
Hash-Based Change Detection
      ↓
Chunking Engine
      ↓
Embedding Generation
      ↓
ChromaDB Vector Storage
      ↓
RAG Context Retrieval
      ↓
Ollama LLM Analysis
      ↓
Structured AI Insights JSON
      ↓
Backend API
      ↓
Dashboard Visualization
```

---

# Features

## AI-Powered Engineering Insights

The platform generates:

* Executive Summary
* Coverage Risk Insights
* Code Quality Insights
* Security Insights
* Technical Recommendations

---

## Incremental Repository Analysis

Only changed files are:

* Re-scanned
* Re-embedded
* Re-analyzed

This significantly improves performance for large repositories.

---

## ChromaDB Vector Search

The system stores repository embeddings in ChromaDB and retrieves relevant contextual code during analysis.

---

## Multi-Repository Support

Supports analyzing multiple repositories simultaneously.

Example:

* Java Repository
* C++ Repository
* Python Repository
* JavaScript Repository

---

## AI-Based Code Intelligence

The platform can be extended to support:

* AI Code Review
* Security Vulnerability Detection
* Technical Debt Analysis
* PR Review Automation
* Bug Prediction
* Deployment Readiness Analysis
* AI Test Case Generation

---

# Tech Stack

| Component             | Technology            |
| --------------------- | --------------------- |
| AI Model              | Ollama (Phi3)         |
| Vector Database       | ChromaDB              |
| Embeddings            | Sentence Transformers |
| Backend Integration   | REST API              |
| Repository Management | GitPython             |
| Programming Language  | Python                |
| Cache System          | File Hashing          |
| CI/CD Integration     | Jenkins               |
| Database              | PostgreSQL JSONB      |

---

# Project Structure

```text
ai_engine/
│
├── analysis/
│   └── ai_analysis.py
│
├── cache/
│   └── file_hashes.json
│
├── chroma_db/
│
├── data/
│   └── coverage.json
│
├── engine/
│   ├── chunking_engine.py
│   ├── repo_context_engine.py
│   ├── retrieval_engine.py
│   └── summary_engine.py
│
├── prompts/
│   └── executive_prompt.py
│
├── repositories/
│   ├── java-repo/
│   └── Cpp-repo/
│
├── services/
│   ├── api_service.py
│   ├── chroma_service.py
│   ├── embedding_service.py
│   ├── git_service.py
│   ├── hash_service.py
│   ├── json_parser.py
│   ├── llm_service.py
│   └── repo_scanner.py
│
├── .env
├── app.py
├── config.py
└── requirements.txt
```

---

# Setup Instructions

## 1. Clone Repository

```bash
git clone <your-repository-url>
cd ai_engine
```

---

## 2. Create Virtual Environment

```bash
python -m venv venv
```

Activate environment:

### Windows

```bash
venv\Scripts\activate
```

### Linux / Mac

```bash
source venv/bin/activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Install Ollama

Download and install Ollama:

```text
https://ollama.com
```

Pull Phi3 model:

```bash
ollama pull phi3
```

Verify:

```bash
ollama list
```

---

# Environment Variables

Create `.env`

```env
MODEL_NAME=phi3

OLLAMA_URL=http://localhost:11434/api/generate

CHROMA_DB_PATH=chroma_db

CHROMA_COLLECTION=repository_embeddings

API_URL=http://10.33.7.113:8000/api/dashboard/ai-insights
```

---

# Input Coverage Report

Place coverage JSON inside:

```text
data/coverage.json
```

---

# Run Application

```bash
python app.py
```

---

# Expected Output

```text
Pulling Latest Changes: java-repo
Pulling Latest Changes: Cpp-repo

Scanning Repository: repositories/java-repo

Changed Files Detected: 2

Stored 5 optimized chunks

RAW AI RESPONSE
...

200
AI insights saved successfully
```

---

# Incremental Caching

The platform uses SHA256 hashing to detect file changes.

Only modified files are:

* Reprocessed
* Re-embedded
* Re-analyzed

Cache stored in:

```text
cache/file_hashes.json
```

---

# ChromaDB Vector Storage

Embeddings are stored inside:

```text
chroma_db/
```

The vector database persists between builds.

---

# AI Insight JSON Format

```json
{
  "executiveSummary": "",
  "coverageRiskInsight": "",
  "codeQualityInsight": "",
  "securityInsight": "",
  "recommendations": []
}
```

---

# Supported Languages

* Java
* C++
* Python
* JavaScript
* TypeScript

---

# Jenkins Automation Flow

```text
Jenkins Build
      ↓
Generate coverage.json
      ↓
Transfer JSON to AI VM
      ↓
Trigger app.py
      ↓
AI Analysis Starts
      ↓
Insights Stored in Backend
      ↓
Dashboard Updated
```

---

# Performance Optimization

The platform includes:

* Incremental hashing
* Chunk optimization
* Lightweight retrieval
* Limited embedding generation
* Optimized prompt engineering

Designed for:

* Low-resource VMs
* CPU-only environments
* CI/CD pipelines

---

# Future Enhancements

Planned AI capabilities:

* AI PR Review
* AI Security Scanner
* AI Bug Prediction
* AI Technical Debt Analysis
* AI Test Case Generation
* AI Architecture Analysis
* AI Change Impact Analysis
* AI Engineering Chatbot

---

# Author

Harshal

---

# License

This project is intended for educational and enterprise engineering analysis purposes.
