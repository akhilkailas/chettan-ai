# CHETTAN – Build Your Own Local AI Assistant
### A Beginner-Friendly, Step-by-Step Development Guide

**Project:** CHETTAN  
**Full form:** Cognitive Helper for Everyday Tasks, Thinking, Automation and Navigation  
**Documentation version:** 0.1  
**Last updated:** 20 December 2026  
**Status:** Active development

---

# 1. Introduction

## 1.1 What are we building?

CHETTAN is a privacy-focused, locally running AI personal assistant.

The objective is to create an AI assistant that can:

- Understand and respond to user questions.
- Run a language model locally instead of depending entirely on cloud AI services.
- Remember previous conversations.
- Store important personal information and project details.
- Retrieve information from uploaded documents.
- Understand context before generating responses.
- Eventually support voice interaction and Malayalam/Manglish conversations.

The idea is simple:

**Build an AI assistant that knows how to talk, remembers useful information and can retrieve knowledge when needed.**

## 1.2 Who is this guide for?

This guide is intended for:
- Beginners learning Artificial Intelligence.
- Developers interested in running LLMs locally.
- People interested in building personal AI assistants.
- Developers exploring RAG, embeddings and AI memory.
- Anyone who wants to understand how different AI components work together.

No advanced AI knowledge is required. Basic Python knowledge will be helpful.

---

# 2. Technology Stack

These are the technologies used in the current implementation.

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Ollama | Runs AI models locally |
| Qwen 2.5 | Language model |
| nomic-embed-text | Converts text into embeddings |
| ChromaDB | Stores and retrieves document embeddings |
| SQLite | Stores conversations and long-term memories |
| pypdf | Extracts text from PDF documents |
| JSON | Structures AI memory-classification responses |

## 2.1 Understanding the components

### Python
Python is the language used to build CHETTAN's logic.

Think of Python as the brain's operating system. It coordinates all the other components.

### Ollama
Ollama allows us to download and run AI models on our own computer.

Instead of sending every question to an external AI service, we can run a model locally.

### Qwen 2.5
Qwen is the Large Language Model (LLM).

It understands user input and generates responses.

### Embeddings
Embeddings convert text into numerical representations called vectors.

For example:

"CHETTAN is an AI assistant."

This sentence gets converted into a numerical vector that represents its semantic meaning.

Similar meanings should produce relatively similar vectors.

### ChromaDB
ChromaDB stores document embeddings and helps retrieve relevant information.

Think of it as a searchable digital library.

### SQLite
SQLite stores structured information in a local database.

We use it for:
- Conversation history.
- Personal memory.
- Project memory.

### pypdf
pypdf extracts readable text from PDF documents so that CHETTAN can use them as a knowledge source.

---

# 3. Initial Development Environment

## Step 1: Prepare the computer

Our initial development environment:

- Windows 10
- MSI laptop
- Intel Core i7 8th Generation
- 8 GB RAM
- SSD storage

A machine with more RAM will generally provide a better experience when running local language models.

The actual model performance depends on model size, quantisation, available memory and hardware acceleration.

## Step 2: Install Python

Download Python from:

https://www.python.org/downloads/

During installation, enable:

`Add Python to PATH`

Verify installation using Command Prompt or PowerShell:

```bash
python --version
```

Check pip:

```bash
python -m pip --version
```

## Step 3: Install Ollama

Download Ollama:

https://ollama.com/download

Install it and open Command Prompt.

Verify:

```bash
ollama --version
```

Ollama provides the local runtime through which Python communicates with the AI model.

## Step 4: Download the language model

Our initial model was Qwen 2.5 1.5B.

```bash
ollama pull qwen2.5:1.5b
```

We subsequently explored Qwen 2.5 3B.

```bash
ollama pull qwen2.5:3b
```

Test the model:

```bash
ollama run qwen2.5:3b
```

Ask a simple question.

If the model responds, local LLM execution is working.

Exit the interactive session using:

```text
/bye
```

**Important:** The latest saved code snapshots contain references to both 1.5B and 3B. Before publishing a final reproducible setup, verify which model is configured in the current working `main.py`.

---

# 4. Create the Python Project

Create a project folder:

```bash
mkdir CHETTAN
cd CHETTAN
```

Install the initial Python dependencies:

```bash
python -m pip install --upgrade pip

python -m pip install ollama pypdf chromadb
```

Check that the packages are available:

```bash
python -m pip show ollama
python -m pip show pypdf
python -m pip show chromadb
```

Recommended initial project structure:

```text
CHETTAN/
│
├── main.py
├── memory.py
├── read_pdf.py
│
├── knowledge/
│   └── CHETTAN_AI_Knowledge_Guide_v1.pdf
│
├── chroma_db/
│
├── chettan_memory.db
│
└── docs/
    ├── LOCAL-AI-ASSISTANT-BUILD-GUIDE.md
    ├── architecture.md
    ├── development-journal.md
    ├── product-decisions.md
    └── roadmap.md
```

The structure may change as the project grows.

---

# 5. Build the First Working Chatbot

## Step 5: Understand how an LLM chatbot works

The basic workflow:

1. User enters a question.
2. Python receives the question.
3. Python sends it to Ollama.
4. Ollama passes it to Qwen.
5. Qwen generates an answer.
6. Python displays the answer.

At this stage, the assistant has no permanent memory.

## Step 6: Create main.py

Create a Python file named:

`main.py`

The basic implementation uses the Ollama Python library.

Example:

```python
import ollama

response = ollama.chat(
    model="qwen2.5:3b",
    messages=[
        {
            "role": "user",
            "content": "Hello, who are you?"
        }
    ]
)

print(response["message"]["content"])
```

Run:

```bash
python main.py
```

This verifies communication between Python and Ollama.

## Step 7: Give CHETTAN a personality

We added a system prompt to define CHETTAN's behaviour.

Our personality requirements:

- Friendly and practical.
- Witty with occasional sarcasm.
- Behaves like a clever Malayali friend.
- Uses simple English by default.
- Occasionally uses short Manglish expressions.
- Prioritises clarity over humour.
- Does not invent facts.
- Admits when it does not know something.

The system prompt is included in the `messages` list in `main.py`.

**Learning:** A system prompt defines the assistant's behaviour. It does not retrain the language model.

---

# 6. Add Conversation History

## Step 8: Understand conversation memory

A language model does not automatically remember previous sessions.

We need to provide previous messages again when generating a response.

Initially, we used a Python list:

```python
messages = [
    {
        "role": "system",
        "content": "You are CHETTAN..."
    }
]
```

When the user enters a message, we append it to the list.

After receiving a response, we append the assistant's answer.

This gives CHETTAN context within the current session.

However, closing the application destroys this temporary Python state.

We needed permanent storage.

---

# 7. Introduce SQLite for Persistent Memory

## Step 9: Understand SQLite

SQLite is a lightweight database stored in a local file.

We selected SQLite because:
- It does not require a separate database server.
- It works locally.
- It is lightweight.
- It supports structured information.
- It is suitable for our initial personal assistant.

## Step 10: Create memory.py

We separated database operations from the main application.

This makes the project easier to maintain.

The initial database contained two tables:

**messages**

Stores conversation history.

**personal_memory**

Stores important personal facts.

Later, we introduced a third table:

**project_memory**

Stores information about individual projects.

The current database design includes:

```sql
CREATE TABLE IF NOT EXISTS messages (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    role TEXT NOT NULL,
    content TEXT NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

```sql
CREATE TABLE IF NOT EXISTS personal_memory (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    fact TEXT NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

```sql
CREATE TABLE IF NOT EXISTS project_memory (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    project_name TEXT NOT NULL,
    detail TEXT NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

## Step 11: Implement database functions

The `memory.py` file contains functions for:

- `init_db()` – Creates the database tables.
- `save_message()` – Saves conversation messages.
- `load_history()` – Loads the last 10 messages.
- `save_fact()` – Saves personal information.
- `load_facts()` – Retrieves personal information.
- `save_project()` – Saves project information.
- `load_projects()` – Retrieves project information.

We also introduced duplicate detection and memory retrieval functions.

The database is stored locally as:

`chettan_memory.db`

## Step 12: Connect SQLite to main.py

We import the required functions:

```python
from memory import (
    init_db,
    save_message,
    load_history,
    save_fact,
    load_facts
)
```

Initialise the database:

```python
init_db()
```

Load the previous conversation:

```python
messages.extend(load_history())
```

Save user messages:

```python
save_message("user", user_input)
```

Save assistant responses:

```python
save_message("assistant", answer)
```

**Result:** CHETTAN can now restore recent conversation history after restarting the application.

Note: The current implementation restores the last 10 messages, not unlimited conversational context.

---

# 8. Introduce RAG – Retrieval-Augmented Generation

## Step 13: Why did we need RAG?

A language model already has general knowledge.

However, we wanted CHETTAN to answer questions using information from documents that we provide.

For example:

- What does our project documentation say?
- What are the important components of the system?
- What information is available in a particular PDF?

This is where RAG comes in.

RAG stands for Retrieval-Augmented Generation.

It combines two operations:

**Retrieval:** Find relevant information from a knowledge source.

**Generation:** Give that information to the language model so it can formulate an answer.

## Step 14: Prepare the knowledge document

We selected a CHETTAN AI Knowledge Guide as our initial PDF knowledge source.

The file was placed inside:

```text
knowledge/
    CHETTAN_AI_Knowledge_Guide_v1.pdf
```

## Step 15: Extract text from PDF

We installed pypdf:

```bash
python -m pip install pypdf
```

We created:

`read_pdf.py`

The script uses:

```python
from pypdf import PdfReader
```

The purpose is to:
1. Open the PDF.
2. Read its pages.
3. Extract text.
4. Prepare the extracted content for further processing.

Run:

```bash
python read_pdf.py
```

The first version was used to verify PDF text extraction.

## Step 16: Understand chunking

We cannot always send an entire large document to an LLM.

Instead, we divide the document into smaller sections called chunks.

Example:

Original document:

```text
Page 1: Introduction
Page 2: AI architecture
Page 3: Memory
Page 4: RAG
```

These sections can be split into smaller text chunks.

Why?

Because smaller sections make it easier to retrieve the information relevant to a question.

The exact chunk size and overlap should be documented when the current ingestion script is finalised.

## Step 17: Generate embeddings

We downloaded the embedding model:

```bash
ollama pull nomic-embed-text
```

We used Ollama to generate embeddings.

Example:

```python
embedding_response = ollama.embed(
    model="nomic-embed-text",
    input="What is artificial intelligence?"
)

question_embedding = embedding_response["embeddings"][0]
```

We verified that the generated embedding contained 768 dimensions.

**Important:** Qwen generates answers. nomic-embed-text generates embeddings. They perform different jobs.

## Step 18: Store embeddings in ChromaDB

We introduced ChromaDB as our vector database.

Initialisation:

```python
import chromadb

client = chromadb.PersistentClient(
    path="./chroma_db"
)
```

Connect to our collection:

```python
collection = client.get_collection(
    name="chettan_knowledge"
)
```

The collection is named:

`chettan_knowledge`

The document ingestion workflow prepares text chunks, generates embeddings and stores the chunks with their corresponding vectors.

This allows us to retrieve relevant information later.

## Step 19: Retrieve relevant knowledge

When the user asks a question:

1. Generate an embedding for the question.
2. Search ChromaDB.
3. Retrieve the closest matching document chunks.
4. Combine the retrieved text into context.
5. Send the context and question to Qwen.

Our current retrieval code uses:

```python
results = collection.query(
    query_embeddings=[question_embedding],
    n_results=min(3, collection.count())
)
```

The retrieved documents are combined:

```python
documents = results["documents"][0]

context = "\n\n".join(documents)
```

We currently retrieve up to three relevant chunks.

## Step 20: Send retrieved knowledge to Qwen

We construct a prompt containing:

- User question.
- Retrieved document information.
- Instructions for answering.

The language model then generates the final response.

An important instruction is that CHETTAN should not pretend that general knowledge came from the PDF.

**Result:** We introduced document-based question answering using RAG.

---

# 9. Build Intelligent Memory

## Step 21: Identify the problem with basic memory

Initially, we used commands such as:

`Remember that I prefer simple English.`

This works, but it requires users to explicitly tell the assistant what to remember.

We wanted CHETTAN to identify potentially useful information automatically.

However, automatically saving every conversation would create unnecessary memories.

We needed a classification mechanism.

## Step 22: Introduce memory classification

We introduced an LLM-based memory classifier.

It classifies messages into four categories:

| Category | Meaning |
|---|---|
| PERSONAL | Stable personal facts and preferences |
| PROJECT | Information about ongoing projects |
| CONVERSATION | General questions and discussions |
| UNCERTAIN | Vague statements or possible future intentions |

Only PERSONAL and PROJECT information should be considered for long-term storage.

CONVERSATION and UNCERTAIN information should not be automatically stored as long-term memories.

## Step 23: Ask the model to return JSON

We use Ollama's structured JSON response mode:

```python
response = ollama.chat(
    model="qwen2.5:1.5b",
    format="json",
    messages=[
        {
            "role": "system",
            "content": "Classify the user's message..."
        },
        {
            "role": "user",
            "content": user_input
        }
    ]
)
```

The expected response structure:

```json
{
    "category": "PERSONAL",
    "should_remember": true,
    "memory": "The user prefers simple English",
    "project_name": null
}
```

For project information, the classifier also provides a project name.

## Step 24: Introduce user approval

We decided that CHETTAN should ask permission before saving information.

Example:

```text
CHETTAN: Should I remember this?
(yes/no):
```

For project information:

```text
CHETTAN: Should I remember this
under the CHETTAN project?
(yes/no):
```

This prevents unwanted automatic memory storage.

## Step 25: Implement duplicate detection

We introduced `is_duplicate()`.

The purpose is to avoid saving the same information repeatedly.

We also introduced checks for existing project information before asking for approval.

This makes memory storage more organised.

## Step 26: Retrieve relevant memories

Storing memories is only half the job.

CHETTAN must also find the right memories when answering questions.

We introduced:

```python
retrieve_memories(query, limit=5)
```

The current implementation uses keyword matching.

It:
1. Extracts words from the user's question.
2. Removes common stop words.
3. Compares remaining words with saved memories.
4. Assigns relevance scores.
5. Returns the highest-scoring results.

These retrieved memories are added to the prompt before Qwen generates an answer.

**Important:** This is currently keyword-based retrieval, not semantic vector search for personal memory.

Document RAG and personal/project memory are separate retrieval mechanisms.

## Step 27: Display saved memories

We introduced:

```python
show_memories()
```

This displays:

- Personal memories.
- Project memories.

We also added multiple recall phrases so users can ask CHETTAN what it remembers.

---

# 10. Current Architecture

The current application combines three major capabilities:

1. LLM-based response generation.
2. Document retrieval through RAG.
3. Persistent memory retrieval through SQLite.

Simplified architecture:

```text
              USER INPUT
                   |
                   v
              main.py
                   |
          +--------+--------+
          |        |        |
          v        v        v
       Memory   Knowledge  Conversation
     Classifier  Retrieval   History
          |        |        |
          v        v        v
       SQLite   ChromaDB   SQLite
          |        |        |
          +--------+--------+
                   |
                   v
             Context Building
                   |
                   v
                 Ollama
                   |
                   v
                Qwen LLM
                   |
                   v
              FINAL RESPONSE
```

---

# 11. Current Project Status

**Last verified documentation checkpoint: 20 December 2026.**

| Component | Status |
|---|---|
| Python environment | Implemented |
| Ollama integration | Implemented |
| Qwen local inference | Implemented |
| CHETTAN personality | Implemented |
| Conversation history | Implemented |
| SQLite persistence | Implemented |
| Personal memory | Implemented |
| Project memory | Implemented |
| PDF text extraction | Implemented |
| Embedding generation | Implemented |
| ChromaDB integration | Implemented |
| Document retrieval | Implemented |
| RAG response generation | Implemented |
| Intelligent memory classification | In progress |
| Memory approval workflow | Implemented in development snapshots; requires final regression testing |
| Memory duplicate detection | Implemented |
| Long-term memory retrieval | Implemented using keyword matching |
| Voice interaction | Planned |
| Raspberry Pi deployment | Planned |
| Malayalam voice support | Planned |

The implementation status above describes development snapshots, not a production-ready release. The latest working files should be tested together before declaring a stable release.

---

# 12. Important Development Decisions

These decisions should remain documented as the project evolves.

| Decision | Reason |
|---|---|
| Local LLM using Ollama | Reduce dependence on cloud AI |
| Qwen 2.5 | Run a relatively lightweight language model locally |
| SQLite | Simple persistent storage |
| ChromaDB | Document vector retrieval |
| nomic-embed-text | Dedicated embedding generation |
| Separate personal and project memory | Improve memory organisation |
| Ask before saving memories | Maintain user control |
| Keyword-based memory retrieval initially | Keep the first implementation simple |

---

# 13. Known Limitations and Technical Debt

The current implementation is an experimental local assistant.

Important areas to improve:

1. Verify consistent model configuration across the main application and memory classifier.
2. Improve memory classification accuracy.
3. Test approval handling and database save operations.
4. Improve duplicate detection.
5. Improve memory retrieval beyond keyword matching.
6. Add source metadata and citations to retrieved document chunks.
7. Handle PDF updates and deletion of outdated document embeddings.
8. Add error handling when Ollama or ChromaDB is unavailable.
9. Avoid sending unlimited conversation history to the model.
10. Protect database files and other private user information.

These are improvement opportunities, not claims that the existing application already supports them.

---

# 14. How to Run CHETTAN

Before running the application:

1. Ensure Ollama is installed.
2. Ensure the required models are downloaded.
3. Ensure Python dependencies are installed.
4. Ensure the ChromaDB collection exists and contains the expected documents.
5. Ensure `memory.py` and `main.py` are compatible.

Start the application:

```bash
python main.py
```

Expected terminal greeting:

```text
================================
       CHETTAN ONLINE
 Entha mone, entha pani?
 Type 'exit' to leave.
================================
```

You can now interact with CHETTAN.

Exit:

```text
exit
```

---

# 15. Future Development Roadmap

The following is a proposed roadmap, not a list of completed features.

## Phase 1 – Stabilise the existing assistant

- Verify all current functions.
- Fix memory classification issues.
- Test project memory saving.
- Improve error handling.
- Create repeatable test cases.

## Phase 2 – Improve RAG

- Better document chunking.
- Metadata-based retrieval.
- Source references in responses.
- Document update and deletion.
- Retrieval quality evaluation.

## Phase 3 – Improve intelligent memory

- Better classification.
- Better memory retrieval.
- Memory editing and deletion.
- Memory confidence and relevance.
- Improved duplicate detection.

## Phase 4 – Voice assistant

- Speech-to-text.
- Text-to-speech.
- Wake-word detection.
- Voice interaction.
- Support for Malayalam and Manglish.

## Phase 5 – Hardware deployment

- Explore Raspberry Pi deployment.
- Optimise lightweight model execution.
- Test offline operation.
- Evaluate hardware performance and memory requirements.

---

# 16. Documentation Maintenance Rules

This is an evolving project. The documentation must evolve with the code.

We will maintain four supporting documents:

### LOCAL-AI-ASSISTANT-BUILD-GUIDE.md
The complete step-by-step tutorial.

Update when:
- A new feature is implemented.
- An installation procedure changes.
- The architecture changes.
- A new development stage is completed.

### architecture.md
Describes the system architecture, components, communication and data flow.

Update whenever the technical architecture changes.

### development-journal.md
Records what was actually done during development.

Each entry should contain:
- Date.
- Objective.
- What was implemented.
- Commands used.
- Problems encountered.
- How the problem was resolved.
- Result.

Write naturally, in the developer's own voice.

### product-decisions.md
Records important decisions and why they were made.

Each entry should contain:
- Decision.
- Context.
- Alternatives considered.
- Reason for choosing the approach.
- Trade-offs.
- Future reconsideration criteria.

### Documentation update workflow

Whenever we complete a feature:

1. Update the source code.
2. Test the feature.
3. Record the implementation in `development-journal.md`.
4. Record important technical or product decisions in `product-decisions.md`.
5. Update `architecture.md` if the architecture changed.
6. Update this `LOCAL-AI-ASSISTANT-BUILD-GUIDE.md` so another developer can reproduce the implementation.
7. Update the project roadmap.

**Documentation rule:** Never document an implementation as completed until it has been tested.

---

# 17. Final Note

CHETTAN started as a simple Python chatbot running a local language model.

Over time, we introduced conversation history, SQLite persistence, document retrieval, embeddings, ChromaDB and intelligent memory classification.

The most important learning from this project is that building an AI assistant is not simply about connecting an LLM to a chatbot interface.

It involves several components working together:

- Language models.
- Prompt engineering.
- Data storage.
- Embeddings.
- Vector databases.
- Retrieval systems.
- Memory management.
- Application logic.
- Testing and evaluation.

This guide will continue to grow as we develop CHETTAN.

**The goal is not just to build CHETTAN. The goal is to understand how to build an AI assistant from the ground up.**

---

**Document maintenance**

- Current version: 0.1
- Last updated: 20 December 2026
- Next review: After the next verified development milestone
- Maintained as: `docs/LOCAL-AI-ASSISTANT-BUILD-GUIDE.md`
