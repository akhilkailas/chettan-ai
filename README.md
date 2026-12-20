# CHETTAN AI

**CHETTAN** stands for **Cognitive Helper for Everyday Tasks, Thinking, Automation and Navigation**.

A personal AI assistant I'm building to learn how local AI systems work — starting with a simple chatbot and gradually exploring memory, semantic search and RAG.

## Why I started

I wanted to understand how an AI assistant could run on my own computer and remember useful information between conversations.

This began as a learning project. The problem and target users are still hypotheses; I have not yet validated them through user interviews.

## What I'm exploring

- Running a language model locally using Ollama.
- Connecting the model to a Python application.
- Saving conversation history and approved memories.
- Using embeddings and ChromaDB to search by meaning.
- Retrieving relevant information to give the model more context.

## Technology

| Part | Technology |
|---|---|
| Application | Python |
| Local model runtime | Ollama |
| Chat model | Qwen 2.5 (model tag in current code: `qwen2.5:1.5b`) |
| Embedding model | `nomic-embed-text` |
| Structured storage | SQLite |
| Vector search | ChromaDB |

## Current status

This is an experimental prototype. The repository contains code for local chat, conversation storage, memory classification, user approval and semantic retrieval. These workflows still need end-to-end testing and fixes before I describe them as reliable features.

The document knowledge collection used by the RAG flow also needs a verified setup and ingestion process.

## Project notes

- [Build Guide](docs/BUILD-GUIDE.md) — how the project is put together and how I currently understand it.
- [Development Journal](docs/development-journal.md) — what I tried, learned, broke and improved.
- [Product Decisions](docs/product-decisions.md) — why I chose an approach and what trade-offs I considered.

## What I plan to learn next

1. Understand the LLM request and response flow.
2. Verify memory classification and user approval.
3. Test semantic memory retrieval.
4. Understand and test the complete RAG pipeline.
5. Measure quality, reliability and response time.
6. Improve the product based on what I learn and feedback from other people.

## Important note

This is a personal learning prototype, not a production-ready assistant. Local processing does not by itself guarantee complete privacy or security. Features and performance will only be marked as working after I have tested them.
