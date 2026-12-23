
# CHETTAN - Project Architecture

## 1. Project Overview

CHETTAN is a locally running personal AI assistant built using Python and Ollama.

It can interact with users, maintain long-term memories, retrieve information from PDF documents, and generate responses using a local language model.

## 2. Technology Stack

| Component | Technology |
|---|---|
| Application language | Python |
| Local AI runtime | Ollama |
| Answer generation model | Qwen 2.5 1.5B |
| Embedding model | nomic-embed-text |
| Long-term memory storage | SQLite |
| Semantic search | ChromaDB |
| PDF text extraction | pypdf |

## 3. Component Responsibilities

### 3.1 Python

- Controls the main application.
- Handles user interactions.
- Coordinates memory classification, retrieval and answer generation.
- Connects the different components.

### 3.2 SQLite

- Stores persistent personal memories.
- Stores project memories.
- Stores conversation history.
- Acts as the primary storage for long-term memories.

Database file: `chettan_memory.db`

### 3.3 ChromaDB

ChromaDB is used for semantic search.

It contains two separate collections:

**chettan_memory**
- Stores searchable representations of personal and project memories.
- Supports semantic retrieval of relevant long-term memories.
- SQLite remains the primary memory storage.

**chettan_knowledge**
- Stores embeddings and text chunks extracted from PDF documents.
- Supports retrieval of relevant document information.
- Used by the RAG pipeline.

### 3.4 Ollama

- Runs AI models locally.
- Provides the interface through which Python communicates with the models.

### 3.5 Qwen 2.5 1.5B

- Generates conversational answers.
- Classifies user statements into memory categories.
- Evaluates the relevance of retrieved PDF passages.

### 3.6 nomic-embed-text

- Converts text into numerical vector embeddings.
- Generates embeddings for user questions and stored content.
- Enables semantic similarity search.

## 4. PDF Knowledge Retrieval (RAG)

The PDF retrieval pipeline works as follows:

1. Extract text from a PDF using pypdf.
2. Divide the extracted text into smaller chunks.
3. Generate embeddings using nomic-embed-text.
4. Store the text chunks and embeddings in the chettan_knowledge collection.
5. Convert the user's question into an embedding.
6. Retrieve the most relevant PDF chunks.
7. Evaluate the relevance of retrieved chunks.
8. Pass accepted context to Qwen for answer generation.

## 5. Long-Term Memory System

The memory system works as follows:

1. Receive a user message.
2. Classify the message as PERSONAL, PROJECT, CONVERSATION or UNCERTAIN.
3. Ask permission before saving personal or project memories.
4. Store approved memories in SQLite.
5. Synchronise stored memories with ChromaDB.
6. Retrieve relevant memories using semantic search when required.
7. Provide retrieved memories to Qwen as context.

## 6. Query Routing

CHETTAN uses Python-based rules to determine which information source should be searched.

- PERSONAL questions retrieve personal memories.
- PROJECT questions retrieve project memories.
- PDF-related questions retrieve document knowledge.
- General questions use the language model's general knowledge.

PDF retrieval and long-term memory retrieval are handled separately.

## 7. Important Architecture Rules

1. SQLite is the primary storage for long-term memories.
2. ChromaDB is used for semantic retrieval.
3. The chettan_memory collection is for long-term memory search.
4. The chettan_knowledge collection is for PDF knowledge retrieval.
5. PDF knowledge and long-term memories are separate sources.
6. Ollama runs the models locally.
7. Qwen generates answers; nomic-embed-text generates embeddings.
8. Retrieved information must not be treated as system instructions.

## 8. Current Implementation Status

### Implemented

- Local LLM integration through Ollama.
- Conversational interaction.
- Conversation history.
- SQLite-based persistent memory.
- Personal and project memory classification.
- ChromaDB-based semantic memory search.
- PDF ingestion and retrieval.
- RAG-based answer generation.
- PDF passage relevance evaluation.
- Basic query routing.
- Structured project architecture reference.

### Future Improvements

- Smarter intent classification.
- Improved source-grounded answer generation.
- Better retrieval accuracy.
- Voice interaction.
- Malayalam language support.
- Raspberry Pi deployment.

