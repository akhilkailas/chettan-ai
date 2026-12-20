# CHETTAN – Product Decisions

I use this file to record important choices I make while building CHETTAN.

I won't record every small coding choice. I'll add an entry when a decision affects the user experience, privacy, reliability, cost, performance or project direction.

## Product direction

### Decision 004 – Build towards a personal AI companion

**What I chose:** Shape CHETTAN's long-term direction around being a personal AI companion, rather than only a chatbot.

**Why:** My original goal was to learn how to build an AI assistant. As I learned more, I wanted to make that assistant useful across my personal life and the projects I work on. I want it to understand relevant context, help me think and eventually carry out tasks with my permission.

**What this could include:**
- Personal conversations and user-controlled memory.
- Understanding project documents, decisions and progress.
- Research and knowledge retrieval.
- Coding help and troubleshooting.
- Task organisation and approved actions.
- Voice interaction.

**Trade-off:** This is a broad vision. Trying to build everything at once would make the project difficult to develop and evaluate. I'll start with small capabilities, test them and expand based on what I learn.

**Status:** Long-term direction only. These capabilities are not all implemented or validated.

## Decision log

### Decision 001 – Keep the first version local

**What I chose:** Build the first version around a locally running model through Ollama.

**Why:** I wanted to learn how local AI works and explore an assistant that does not need to send every prompt to a hosted AI service.

**Trade-off:** Local models can be slower or less capable than larger hosted models, depending on the computer and model.

**Status:** Current direction. Privacy and performance still need to be tested; local execution alone does not guarantee complete privacy.

### Decision 002 – Use SQLite and ChromaDB for different jobs

**What I chose:** Use SQLite for conversations and saved memory records, and ChromaDB for semantic search.

**Why:** I need a normal database to keep the original records, and a vector database to find related information by meaning.

**Trade-off:** Two storage systems mean extra work to keep the ChromaDB index in sync with SQLite.

**Status:** Implemented in the current code; consistency and retrieval quality still need testing.

### Decision 003 – Ask before saving long-term memories

**What I chose:** Ask for approval before saving a PERSONAL or PROJECT memory.

**Why:** I don't want the assistant to silently decide that every statement should become long-term memory.

**Trade-off:** Asking for approval adds an extra step to the conversation.

**Status:** Present in the current code; needs tests to confirm that rejected or uncertain information is never saved.

## Future entries

For each new decision, I will answer:

- What problem was I trying to solve?
- What options did I consider?
- What did I choose and why?
- What trade-off did I accept?
- How will I know whether the decision worked?

I will update these entries when new evidence changes my thinking.
