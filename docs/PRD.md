# CHETTAN — Product Requirements Document (PRD)

**Version:** 1.0  
**Status:** Initial Draft  
**Product:** CHETTAN  
**Expansion:** Cognitive Helper for Everyday Tasks, Thinking, Automation and Navigation

---

## 1. Product Overview

CHETTAN is a local-first personal AI assistant designed to interact with users, maintain useful long-term memories and retrieve relevant information from previously stored knowledge.

It uses a locally running Large Language Model (LLM), persistent storage and semantic search to provide context-aware assistance.

The product aims to give users greater control over their personal information through local processing and user-approved memory storage.

## 2. Product Objective

Build a functional personal AI assistant that can:

1. Understand and respond to user messages.
2. Maintain conversation history.
3. Identify useful personal and project information.
4. Ask permission before saving long-term memories.
5. Retrieve relevant memories during future conversations.
6. Retrieve information from an external knowledge library.

## 3. Target Users

### Primary Users

Individuals who regularly use AI assistants for:

- Personal productivity.
- Learning and research.
- Project management.
- Personal knowledge management.

### Early Adopters

- Technology enthusiasts.
- Privacy-conscious users.
- Users interested in locally running AI applications.

These are initial target-user hypotheses, pending user research.

## 4. Core User Problems

| Problem | Product Response |
|---|---|
| Repeating information | Persistent memory |
| Losing project context | Project-specific memory |
| Difficulty recalling information | Semantic retrieval |
| Unwanted information storage | User approval before saving |
| Dependence on cloud inference | Local LLM execution |

## 5. Functional Requirements

### FR-01: Conversational Interaction

**Requirement:** Users should be able to interact with CHETTAN using text.

Expected behaviour:
- Accept user messages.
- Generate relevant responses using a local LLM.
- Maintain conversational context.
- Handle empty inputs and exit commands.

**Priority:** Must Have.

### FR-02: Conversation History

**Requirement:** CHETTAN should preserve conversation history between sessions.

Expected behaviour:
- Store user and assistant messages.
- Retrieve recent conversation history when restarting.
- Use previous messages as conversational context.

**Priority:** Must Have.

### FR-03: Intelligent Memory Classification

**Requirement:** CHETTAN should classify user statements.

Classification categories:

| Category | Description |
|---|---|
| PERSONAL | User preferences, skills and personal facts |
| PROJECT | Project information, requirements and decisions |
| CONVERSATION | General questions and discussions |
| UNCERTAIN | Information that cannot be confidently classified |

Only PERSONAL and PROJECT information should be considered for long-term memory.

**Priority:** Must Have.

### FR-04: User-Approved Memory Storage

**Requirement:** CHETTAN must request user approval before saving long-term memories.

Expected behaviour:
- Identify a potential memory.
- Display the information to the user.
- Ask for approval.
- Save only after approval.
- Do not save when permission is denied.

**Priority:** Must Have.

### FR-05: Personal Memory Management

**Requirement:** CHETTAN should store and retrieve personal facts.

Examples:
- User preferences.
- Professional background.
- Personal information explicitly approved for storage.

**Priority:** Must Have.

### FR-06: Project Memory Management

**Requirement:** CHETTAN should maintain separate information associated with individual projects.

Example:

Project: CHETTAN

- Technology: Python and Ollama.
- Database: SQLite.
- Objective: Local personal AI assistant.

**Priority:** Must Have.

### FR-07: Semantic Memory Retrieval

**Requirement:** CHETTAN should retrieve relevant memories based on meaning rather than exact keyword matching.

Expected behaviour:
- Convert stored memories into embeddings.
- Store embeddings in a vector database.
- Convert user queries into embeddings.
- Retrieve relevant memories.
- Include relevant memories in the LLM prompt.

**Priority:** Must Have.

### FR-08: Knowledge Retrieval (RAG)

**Requirement:** CHETTAN should retrieve relevant information from an external knowledge library.

Expected behaviour:
- Process supported documents.
- Generate document embeddings.
- Retrieve relevant document chunks.
- Provide retrieved information to the LLM.
- Distinguish retrieved information from general knowledge.

**Priority:** Must Have for the knowledge-enabled MVP.

## 6. Non-Functional Requirements

| Requirement | Description |
|---|---|
| Privacy | Personal processing and storage should remain local by default. |
| Performance | Responses should be reasonably fast on supported hardware. |
| Reliability | Application should handle model and database errors gracefully. |
| Maintainability | Code should be modular and easy to extend. |
| Usability | Interaction should be simple and understandable. |
| Memory control | Users should control what becomes long-term memory. |

## 7. Proposed Technical Architecture

| Component | Technology | Responsibility |
|---|---|---|
| Application | Python | Application logic |
| LLM Runtime | Ollama | Local model execution |
| Language Model | Qwen 2.5 | Understanding and response generation |
| Embedding Model | nomic-embed-text | Text embeddings |
| Conversation Database | SQLite | Conversation and structured memory storage |
| Vector Database | ChromaDB | Semantic memory and knowledge retrieval |
| Document Processing | Python / PDF libraries | Document extraction and chunking |

SQLite should remain the source of truth for structured memories, while ChromaDB provides semantic search.

## 8. MVP Scope

### Included

- Text-based interaction.
- Local LLM integration.
- Persistent conversation history.
- Personal memory.
- Project memory.
- Memory classification.
- User approval before memory storage.
- Duplicate memory detection.
- Semantic memory retrieval.
- Document-based RAG.

### Excluded from Initial MVP

- Voice interaction.
- Malayalam speech recognition.
- Mobile application.
- Web-based user interface.
- Raspberry Pi deployment.
- Multi-user support.
- Cloud-based synchronisation.

These features may be considered in future releases.

## 9. Success Metrics

These are proposed targets, not measured results.

| Metric | Initial Target |
|---|---|
| Memory classification accuracy | At least 90% on a labelled test set |
| Memory consent compliance | 100% of test cases |
| Memory retrieval relevance | At least 80% relevant results in a manually reviewed test set |
| Conversation persistence | 100% of successfully stored test messages recoverable |
| Duplicate prevention | At least 90% on a defined duplicate test set |

The metrics will be evaluated using a documented test dataset.

## 10. Risks and Constraints

| Risk | Mitigation |
|---|---|
| Small LLM may misclassify information | Evaluate classification and improve prompts |
| Incorrect memory retrieval | Test embedding quality and retrieval relevance |
| Hallucinated responses | Use clear prompting and source-grounded evaluation |
| Hardware limitations | Optimise model size and retrieval |
| Accidental memory storage | Require explicit user approval |
| Database and vector index inconsistency | Keep SQLite as source of truth and provide re-indexing |

## 11. Product Roadmap

### Phase 1 — Core Assistant
- Local LLM.
- Conversational interaction.
- Conversation persistence.

### Phase 2 — Intelligent Memory
- Memory classification.
- Personal and project memory.
- User approval.
- Duplicate detection.

### Phase 3 — Context-Aware Assistant
- Semantic memory retrieval.
- Improved RAG.
- Retrieval evaluation.

### Phase 4 — Enhanced Experience
- Voice interaction.
- Malayalam support.
- Improved user interface.

### Phase 5 — Deployment
- Raspberry Pi experimentation.
- Lightweight model optimisation.
- Offline assistant experience.

## 12. Current Product Status

CHETTAN is an experimental prototype under active development.

Requirements describe the intended MVP. Individual capabilities must be tested and verified before being marked as completed.

---

**Document Owner:** CHETTAN Project  
**Next Review:** After MVP feature validation
