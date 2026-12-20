# CHETTAN – Build Guide

This guide explains how I built CHETTAN, what each part does and what I learned along the way.

I'm learning AI development by building this project. This guide will change as I test things, fix problems and add features. It is not meant to be a perfect technical manual.

## 1. What I wanted to build

I wanted a personal assistant that could run on my own computer, chat with me and remember useful information between sessions.

I started with a simple chatbot. Then I began exploring how to give it conversation history, long-term memory and the ability to find information by meaning.

The idea is still a work in progress. I have not yet validated the need with a wider group of users.

## 2. What I used

| Part | Technology | Why I used it |
|---|---|---|
| Main application | Python | To connect the different parts |
| Local model runtime | Ollama | To run an LLM on my computer |
| Chat and classification model | Qwen 2.5 | To generate replies and classify possible memories |
| Structured storage | SQLite | To save conversations and approved memories |
| Embeddings | nomic-embed-text | To turn text into numerical vectors |
| Vector search | ChromaDB | To find memories and document content by similarity |

**Model note:** The current main.py in this repository calls qwen2.5:1.5b. The README previously mentioned 3B. I need to check my installed Ollama models and make the code and documentation consistent.

## 3. How the parts work together

At a high level:

1. I type a message into the Python application.
2. Python decides whether it is a question or a statement that might be worth remembering.
3. For a statement, the local Qwen model classifies it as PERSONAL, PROJECT, CONVERSATION or UNCERTAIN.
4. If it is a PERSONAL or PROJECT memory, CHETTAN asks me before saving it.
5. Approved memories are stored in SQLite.
6. The memory text is converted into an embedding and indexed in ChromaDB.
7. When I ask a question, CHETTAN creates an embedding for the question and searches for related memories.
8. It can also retrieve relevant document chunks from a ChromaDB knowledge collection.
9. Python puts the question and retrieved context into a prompt and sends it to Qwen.
10. Qwen generates the reply.

This is my current understanding of the flow. I still need to test each part and improve error handling.

## 4. What the main files do

### main.py

This is the starting point of the application. It:
- accepts messages from me;
- loads recent conversation history;
- calls the model through Ollama;
- classifies possible memories;
- asks for permission before saving;
- retrieves relevant memory and document context;
- sends the prepared prompt to the model.

### memory.py

This contains the SQLite and memory-related functions. It:
- creates the database tables;
- saves and loads conversation history;
- saves and loads personal and project memories;
- checks for possible duplicate memories;
- syncs saved memories into ChromaDB;
- retrieves memories using semantic similarity.

## 5. How I set up the project

These are the main setup steps I followed. Exact package versions and the final setup instructions still need to be recorded.

1. Install Python.
2. Install Ollama.
3. Download a Qwen model using Ollama.
4. Download the nomic-embed-text embedding model.
5. Install the Python packages used by the project:

```bash
python -m pip install ollama chromadb
```

6. Keep main.py and memory.py in the project folder.
7. Run the application:

```bash
python main.py
```

Before treating these as complete reproduction instructions, I need to verify them on a clean setup and record the model names and package versions.

## 6. Things I still need to verify

I found a few things in the current repository code that need attention:

- main.py uses the model name qwen2.5:1.5b, while the README says Qwen 2.5 3B.
- memory.py calls ollama.embed() but does not currently import the ollama package. This needs fixing and testing.
- main.py expects a ChromaDB collection named chettan_knowledge to already exist.
- I need to document and test the process that creates and fills that knowledge collection.
- I need to test whether the correct memories are retrieved, not just whether a search returns results.
- I need to check what happens when Ollama or ChromaDB is unavailable.

These are known gaps, not completed features.

## 7. What I want to learn next

- Understand how an LLM processes a prompt and generates a response.
- Understand embeddings and similarity search more deeply.
- Test whether memory classification is correct.
- Test whether retrieved memories are actually relevant.
- Understand the complete document ingestion and RAG process.
- Measure response time and the quality of answers.
- Improve error handling and memory controls.

## 8. Updating this guide

Whenever I make a meaningful change, I will update the relevant section with:
- what I changed;
- why I changed it;
- how I tested it;
- what worked or failed;
- what I still need to improve.

I will only mark a feature as working after I have tested it.

---

*This guide is a living document. It records what I currently understand, and it will grow with the project.*
