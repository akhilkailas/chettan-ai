# CHETTAN — System Architecture

**Version:** 1.0  
**Status:** Architecture based on current prototype

## 1. Architecture Overview

CHETTAN follows a local-first architecture where Python coordinates the interaction between the language model, databases and retrieval components.

The application uses:

- Python for application logic.
- Ollama for local AI model execution.
- Qwen 2.5 for language generation and memory classification.
- SQLite for persistent conversation and structured memory storage.
- ChromaDB for semantic search.
- nomic-embed-text for generating text embeddings.

## 2. High-Level Architecture

```text
                 USER
                   |
                   v
          Python Application
                main.py
                   |
          +--------+---------+
          |                  |
          v                  v
   Memory Classification   Question Handling
          |                  |
          v                  v
      Qwen via Ollama    Embedding Generation
          |                  |
          v             +----+-----+
    User Approval       |          |
          |             v          v
          v         ChromaDB    SQLite
       SQLite        Search    History
          |
          v
    Memory Indexing
          |
          v
       ChromaDB

                   |
                   v
          Context Preparation
                   |
                   v
             Ollama / Qwen
                   |
                   v
             AI Response
                   |
                   v
             User Output
```

## 3. Application Layer — Python

**File:** `main.py`

Python coordinates the complete application workflow.

Responsibilities:

- Accept user input.
- Maintain the system prompt and conversation context.
- Classify potential memories.
- Request user approval.
- Retrieve relevant memories.
- Retrieve relevant document knowledge.
- Prepare prompts.
- Generate and display responses.

The application delegates database operations to `memory.py`.

## 4. Language Model Layer — Ollama and Qwen

**Runtime:** Ollama  
**Model referenced in current code:** Qwen 2.5 1.5B

Ollama runs the language model locally and exposes an interface that the Python application uses.

Qwen performs two main tasks:

### A. Memory Classification

The model identifies whether user input belongs to:

- PERSONAL
- PROJECT
- CONVERSATION
- UNCERTAIN

Only PERSONAL and PROJECT information is considered for long-term storage.

### B. Response Generation

The model receives:

- The user's question.
- Recent conversation history.
- Retrieved document information.
- Relevant long-term memories.

It generates a response using the available context.

**Note:** The current repository code references `qwen2.5:1.5b`. Confirm the actual installed model before updating the project documentation to claim a different model.

## 5. Persistent Storage Layer — SQLite

**File:** `memory.py`

SQLite provides structured and persistent storage.

The current database contains three tables:

| Table | Purpose |
|---|---|
| messages | Stores user and assistant conversations |
| personal_memory | Stores approved personal facts |
| project_memory | Stores approved project information |

SQLite acts as the source of truth for long-term memories.

Conversation history is retrieved from the database when the application starts.

## 6. Vector Database — ChromaDB

ChromaDB provides semantic search capabilities.

The application uses two collections:

| Collection | Purpose |
|---|---|
| chettan_knowledge | Stores document knowledge for RAG |
| chettan_memory | Stores indexed personal and project memories |

Unlike traditional keyword searches, vector search helps retrieve information based on semantic similarity.

For example:

Stored memory:
"The user is developing a personal AI assistant."

User query:
"What am I building?"

Semantic retrieval can identify the relevant memory even though the wording is different.

## 7. Embedding Model — nomic-embed-text

Embeddings convert text into numerical representations called vectors.

CHETTAN uses `nomic-embed-text` to:

1. Convert approved memories into embeddings.
2. Convert user questions into embeddings.
3. Search ChromaDB for semantically relevant information.

The current embedding workflow is implemented through Ollama.

## 8. Memory Processing Workflow

The memory workflow follows these steps:

1. User enters information.
2. Python sends the statement to the classifier.
3. Qwen identifies the information category.
4. Python checks whether it is PERSONAL or PROJECT.
5. CHETTAN asks the user for permission.
6. Approved information is saved in SQLite.
7. The memory is indexed in ChromaDB.
8. Future questions can retrieve relevant memories.

SQLite remains the source of truth. ChromaDB is the semantic retrieval index.

## 9. RAG Workflow

RAG stands for Retrieval-Augmented Generation.

It allows CHETTAN to use external knowledge while generating responses.

The current application workflow is:

1. Receive the user's question.
2. Generate an embedding using nomic-embed-text.
3. Search the `chettan_knowledge` collection.
4. Retrieve relevant document chunks.
5. Retrieve relevant personal and project memories.
6. Combine the retrieved context with the user question.
7. Send the prepared prompt to Qwen.
8. Generate the final response.

The document ingestion and indexing pipeline is not fully represented in the current `main.py` file.

## 10. Data Flow Summary

| Component | Input | Output |
|---|---|---|
| Python | User message | Application workflow |
| Qwen classifier | User statement | Memory category |
| SQLite | Approved information | Persistent records |
| Embedding model | Text | Numerical vectors |
| ChromaDB | Query vector | Relevant information |
| Qwen generator | Question and context | AI response |

## 11. Technical Decisions

### Why local LLM inference?

- Reduces dependence on cloud-based inference.
- Allows experimentation with local models.
- Gives users more control over where inference happens.

### Why SQLite?

- Lightweight database.
- Simple integration with Python.
- Suitable for a single-user prototype.

### Why ChromaDB?

- Supports vector storage and similarity search.
- Integrates with the local embedding workflow.
- Enables semantic memory retrieval.

### Why separate SQLite and ChromaDB?

SQLite stores structured records reliably.

ChromaDB makes those records searchable by meaning.

Keeping these responsibilities separate makes the architecture easier to maintain.

## 12. Known Technical Gaps

The following items require verification or improvement:

1. `memory.py` uses `ollama.embed()` without importing the Ollama library.
2. The application expects the `chettan_knowledge` collection to exist before startup.
3. The document ingestion pipeline needs to be documented separately.
4. The Qwen model name should be standardised across code and documentation.
5. Error handling for Ollama and ChromaDB failures needs improvement.
6. The SQLite-to-ChromaDB synchronisation process needs testing for consistency.

## 13. Future Architecture Improvements

Potential improvements:

- Separate classification, retrieval and response-generation modules.
- Add a dedicated document ingestion pipeline.
- Introduce memory update and deletion workflows.
- Improve model evaluation and retrieval relevance.
- Add voice input and output.
- Explore lightweight deployment on Raspberry Pi.

These are proposed improvements, not implemented capabilities.

## 14. Architecture Status

**Current status:** Local-first Python prototype with LLM integration, SQLite persistence, ChromaDB semantic retrieval and document-based RAG workflow.

The architecture will evolve as the product develops.
