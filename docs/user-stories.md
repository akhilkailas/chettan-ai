# CHETTAN — User Stories

**Version:** 1.0  
**Status:** Initial Draft

## 1. Introduction

This document describes CHETTAN's functional requirements from the user's perspective.

Each user story follows this format:

**As a [user], I want [functionality], so that [benefit].**

## 2. User Stories

### Epic 1 — Conversational Interaction

**US-01: Send a message**

As a user, I want to send text messages to CHETTAN so that I can interact with my personal AI assistant.

Acceptance Criteria:
- User can enter a text message.
- CHETTAN generates a response.
- Empty messages are ignored.
- User can exit the application.

**US-02: Maintain conversation context**

As a user, I want CHETTAN to understand previous messages so that conversations feel continuous.

Acceptance Criteria:
- Recent conversation history is loaded at startup.
- Previous messages are included in the conversation context.
- New messages are saved.

### Epic 2 — Conversation Persistence

**US-03: Save conversation history**

As a user, I want my conversations to be stored locally so that I can continue using CHETTAN across sessions.

Acceptance Criteria:
- User messages are stored.
- Assistant responses are stored.
- Recent history is retrieved when the application restarts.
- Data is stored in SQLite.

### Epic 3 — Intelligent Memory

**US-04: Classify information**

As a user, I want CHETTAN to identify whether information is personal, project-related or conversational so that only useful information is considered for long-term memory.

Acceptance Criteria:
- Information is classified into PERSONAL, PROJECT, CONVERSATION or UNCERTAIN.
- Questions are not automatically treated as memories.
- Uncertain information is not automatically saved.

**US-05: Approve memory storage**

As a user, I want to approve or reject proposed memories so that I control what CHETTAN remembers.

Acceptance Criteria:
- CHETTAN displays the proposed memory.
- CHETTAN requests permission.
- Approved memories are saved.
- Rejected memories are not saved.

### Epic 4 — Personal Memory

**US-06: Remember personal information**

As a user, I want CHETTAN to remember approved personal information so that future responses can be personalised.

Acceptance Criteria:
- Approved personal facts are saved.
- Duplicate information is detected.
- Saved personal facts can be retrieved.

### Epic 5 — Project Memory

**US-07: Remember project information**

As a user, I want CHETTAN to store information against individual projects so that project context is maintained separately.

Acceptance Criteria:
- Project information is associated with a project name.
- User approval is requested before saving.
- Duplicate project details are detected.
- Project information can be retrieved.

### Epic 6 — Semantic Memory Retrieval

**US-08: Retrieve memories by meaning**

As a user, I want CHETTAN to find relevant memories even when I use different words so that I don't need to remember exact keywords.

Acceptance Criteria:
- Saved memories are converted into embeddings.
- Embeddings are indexed in ChromaDB.
- User queries are converted into embeddings.
- Relevant memories are retrieved.
- Retrieved memories are provided to the LLM as context.

### Epic 7 — Knowledge Retrieval

**US-09: Retrieve information from documents**

As a user, I want CHETTAN to retrieve information from my knowledge documents so that I can ask questions about stored information.

Acceptance Criteria:
- Supported documents can be processed.
- Document content is divided into chunks.
- Embeddings are generated and stored.
- Relevant chunks are retrieved for a question.
- Retrieved information is passed to the LLM.

## 3. Future User Stories

These are not part of the current MVP.

**US-10: Voice interaction**

As a user, I want to speak to CHETTAN so that I can interact without typing.

**US-11: Malayalam interaction**

As a user, I want CHETTAN to understand Malayalam and Manglish so that I can communicate naturally.

**US-12: Raspberry Pi deployment**

As a user, I want to run CHETTAN on a Raspberry Pi so that I can use a compact local AI assistant.

## 4. Prioritisation

| Priority | User Stories |
|---|---|
| Must Have | US-01 to US-07 |
| Should Have | US-08 and US-09 |
| Future | US-10 to US-12 |

## 5. Definition of Done

A user story is considered complete when:

1. Functionality is implemented.
2. Acceptance criteria are tested.
3. Expected behaviour is verified.
4. Known limitations are documented.
5. Relevant code changes are committed to GitHub.

## 6. Current Status

User stories represent planned product behaviour. Implementation and testing status must be tracked separately.


