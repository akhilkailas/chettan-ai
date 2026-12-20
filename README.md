# CHETTAN AI

**CHETTAN** stands for **Cognitive Helper for Everyday Tasks, Thinking, Automation and Navigation**.

CHETTAN is a personal AI companion I'm building to learn how AI assistants work by creating one myself. My long-term goal is to make it useful across my personal life and the projects I work on.

## Why I started

My main motivation was to learn how to build an AI assistant—not just use one.

I wanted to understand the pieces behind an assistant by putting them together myself: a language model, an application, memory and information retrieval. As I learn, I want to turn CHETTAN into something I can use with the different projects I work on.

This is a personal learning project. I have not yet validated a wider customer problem or target user group.

## Long-term vision

I want CHETTAN to grow into a personal AI companion that understands useful context about me and my work, helps me think through problems and can eventually take actions with my permission.

The direction includes:
- **Personal companion:** Have useful conversations and remember information I choose to keep.
- **Project companion:** Understand project documents, retain decisions and help track progress.
- **Knowledge assistant:** Find and explain information from my documents and other trusted sources.
- **Development assistant:** Help me understand code, troubleshoot issues and work through implementation.
- **Task assistant:** Help organise tasks and, eventually, carry out approved actions.
- **Voice companion:** Support natural voice conversations, including Malayalam and Manglish.

These are long-term goals, not a list of features that are all available today. I'll build and test them gradually.

## What I'm exploring now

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

- [Local AI Assistant Build Guide](docs/LOCAL-AI-ASSISTANT-BUILD-GUIDE.md) — step-by-step guide to building the project.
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
