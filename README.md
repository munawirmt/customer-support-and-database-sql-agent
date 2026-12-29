---
title: Enterprise SQL  RAG AI Agent
emoji: 🤖
colorFrom: blue
colorTo: indigo
sdk: gradio
app_file: app.py
pinned: false
---

# 🤖 Enterprise Customer Support, SQL & Multi-Doc RAG AI Agent

An intelligent, production-ready AI Agent built with **LangGraph**, **Google Gemini 3.5**, **FastAPI**, and **Streamlit**. It seamlessly combines **Text-to-SQL** database querying with **Multi-Document Retrieval-Augmented Generation (RAG)** to answer complex customer support queries accurately.

## ✨ Key Features
- **Safe Text-to-SQL Engine:** Translates natural language questions into read-only `SELECT` SQLite queries with built-in SQL injection and mutation protection.
- **Multi-File RAG Knowledge Base:** Supports uploading multiple `.pdf` and `.txt` policy documents via the UI for instant semantic retrieval.
- **Agentic Orchestration (LangGraph):** Dynamically combines structured database records with unstructured policy documents before generating responses.
- **Live Execution Trace:** Built-in UI debugger displaying the generated SQL query, raw database results, and retrieved document chunks in real time.

## 🛠️ Tech Stack
- **Orchestration:** LangGraph, LangChain
- **LLM:** Google Gemini (`gemini-3.5-flash-lite`)
- **Vector Search & Parsing:** Scikit-Learn (TF-IDF Cosine Similarity), PyPDF
- **Database:** SQLite
- **Backend & UI:** FastAPI, Streamlit
- **Tooling:** `uv`, Ruff, Pydantic

## 🚀 Quick Start

1. **Install Dependencies (`uv`):**
   ```bash
   uv sync
   ```
2. **Configure Environment:**
   Copy `.env.example` to `.env` and add your `GEMINI_API_KEY`.
3. **Initialize Sample Database:**
   ```bash
   uv run python -m src.database.seed_db
   ```
4. **Launch Application:**
   ```bash
   uv run streamlit run frontend/app.py
   ```

## 🚀 Live Demo
[Open Customer Support RAG Agent](https://munawirmt-customer-support-database-rag-agent.hf.space)
