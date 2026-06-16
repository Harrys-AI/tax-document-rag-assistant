# Tax Document RAG Assistant

A simple Retrieval-Augmented Generation (RAG) application built with Python, FastAPI, ChromaDB, and embeddings.

## Features

- Document ingestion
- Text chunking
- Embeddings
- Vector search
- Question answering
- Source retrieval
- FastAPI endpoint

## Tech Stack

- Python
- FastAPI
- ChromaDB
- Sentence Transformers
- LangChain
- Embeddings
- Vector Search

## Project Structure

```text
app/
├── main.py
├── rag.py
└── documents.py

data/
└── tax_sample.txt
```

## Example Question

```json
{
  "question": "What expenses are deductible?"
}
```

## Example Response

```json
{
  "answer": "Based on the document, the most relevant information is...",
  "sources": [
    "Business travel expenses are deductible..."
  ]
}
```

## Why I Built This

This project demonstrates core AI engineering concepts including document processing, embeddings, retrieval, and API development.

## Future Improvements

- PDF upload support
- OCR integration
- PostgreSQL integration
- LLM answer generation
- Automated testing