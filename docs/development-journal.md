# CHETTAN – Development Journal

This document records my journey of building CHETTAN, what I learned, the problems I faced and the things I still need to figure out.

I'm not an AI expert. I'm learning AI development by building a project and understanding things along the way.

## Day 1 – Getting started

My main reason for starting CHETTAN was to learn how to build an AI assistant. I didn't want to only learn the concepts or use an existing assistant. I wanted to build one myself and understand how its different parts work.

I decided to call it CHETTAN – Cognitive Helper for Everyday Tasks, Thinking, Automation and Navigation.

At first, the goal was simply to get an assistant running and make it respond to my messages. As I learned more, I started exploring memory, information retrieval and how an assistant could become useful across the different projects I work on.

## A clearer direction – From assistant to personal companion

As the project developed, I started thinking beyond a chatbot.

I want CHETTAN to become a personal companion that understands useful context about me and my work. It should eventually be able to remember project information, understand documents, help with coding and troubleshooting, organise tasks and carry out actions when I approve them.

Voice interaction is also part of the longer-term idea.

These are goals, not completed features. I need to build them one at a time, test whether they work properly and learn from the results.

## Getting a local AI model running

My first step was to understand how I could run an AI model locally.

I installed Python and Ollama and explored different models.

Eventually, I got Qwen running locally through Ollama.

This was my first real experience interacting with an LLM running on my own machine.

**What I learned:**
- An LLM is the model that understands and generates responses.
- Ollama helps me download and run models locally.
- Python allows me to communicate with the model and build the application around it.

## Connecting Python with the AI model

After getting the model running, I started connecting it to my Python application.

I managed to send messages from Python to the local model and receive responses.

This was when CHETTAN started becoming more than just an idea.

## Giving CHETTAN a memory

One problem I noticed was that a normal conversation with an LLM doesn't automatically mean it will remember everything between sessions.

I wanted CHETTAN to remember useful information from previous conversations.

I started exploring SQLite to store conversation history and other information.

Later, I also started working on different types of memory, such as personal information and project-related information.

**What I learned:**
- SQLite can store information even after the application is closed.
- Conversation history and long-term memory are not necessarily the same thing.
- I need to decide what information is worth remembering.

## Exploring embeddings and ChromaDB

I realised that simply storing information wasn't enough.

I wanted CHETTAN to find relevant information even when I asked a question using different words.

This introduced me to embeddings and vector databases.

I explored the `nomic-embed-text` embedding model and ChromaDB.

I learned that embeddings convert text into numerical representations that help compare the meaning of different pieces of text.

I also experimented with storing and retrieving these embeddings.

This was my introduction to semantic search and the idea behind RAG.

## 20 December 2026 – Clarifying the product vision

Today, I took a step back and clarified why I started this project.

My main reason for building CHETTAN is to learn how to make an AI assistant by building one myself. Later, I want to use what I learn to create something that can support the different projects I work on.

I also clarified the bigger direction: I want CHETTAN to become a personal AI companion, not just a chatbot.

In the future, I would like it to:
- Remember useful personal information and details I choose to share.
- Understand my project documents, decisions and progress.
- Help with research, coding and troubleshooting.
- Help organise tasks and eventually carry out actions with my permission.
- Support natural voice conversations.

These are long-term ideas. They are not all available in the current version, and I need to build and test them gradually.

### Documentation updated

I updated three project documents to reflect this clearer direction:
- **README.md:** Explained my original motivation and added the long-term personal companion vision.
- **Product Decisions:** Recorded the decision to guide CHETTAN towards becoming a personal AI companion, while keeping the scope gradual.
- **Development Journal:** Added the clarified motivation and product direction.

I left the detailed build guide unchanged for now.

### What I learned today

I also discussed the difference between an AI assistant and an AI agent.

A simple way to understand it is:
- An **AI assistant** mainly responds to questions and helps with tasks.
- An **AI agent** can work towards a goal by choosing steps and using tools to take actions.

CHETTAN is currently being built as an AI assistant. Agent-like capabilities may come later, once there is a working foundation.

### Decision for the next stage

I considered sharing the project on LinkedIn, but decided to wait until I have a simple working MVP. I would rather show something real than announce the project before it is ready.

**Today's progress was mainly about clarifying the product direction and updating the documentation. No new software feature was implemented today.**

## 21–22 December 2026 – Testing and cleaning up memory

Today, I focused on checking whether CHETTAN was remembering and finding the right information.

I tested how it retrieves personal memories and project memories. During the checks, I found that some information had been saved under the wrong category and some entries had been saved more than once.

### What we achieved

- Corrected **3 memories** that had been placed in the wrong category.
- Removed **4 duplicate memory entries**.
- Created a backup of the SQLite memory database before making changes.
- Synced the corrected memory records with ChromaDB.
- Checked the stored records and search index after the cleanup.

After the cleanup, the database contained:
- **19 personal memories**
- **14 project memories**
- **33 memory entries indexed in ChromaDB**

These counts confirm the records present after the cleanup. They do not, by themselves, prove that every future memory search will return the right result.

### Improving how questions are routed

I also worked on the logic that decides which type of memory CHETTAN should search when I ask a question.

For example, a question about CHETTAN's development should look for project memories, while a question about my personal preferences should look for personal memories.

I updated the question-routing code, but testing showed that programming, learning and CHETTAN-related questions were still being sent to all memory categories instead of the intended category.

So this part is **not fixed yet**. The next step is to improve the rules that recognise project-related and personal questions, then test them again with different examples.

### What I learned

- Saving a memory in the wrong category can make it harder for the assistant to find the right information later.
- Duplicate memories can make search results less useful.
- SQLite stores the original memory records, while ChromaDB helps find records that are similar in meaning.
- When information changes in SQLite, the ChromaDB search index also needs to be kept in sync.
- A feature is not finished just because the code has been changed. It needs to pass tests.

### What I want to do next

- Fix question routing so project questions search project memories and personal questions search personal memories.
- Test the routing with a small set of sample questions.
- Check whether retrieved memories are actually relevant to each question.
- Keep improving memory reliability before adding more features.

**Today's focus was improving the quality of CHETTAN's memory. We cleaned up incorrect and duplicate records, verified the updated memory counts, and identified a remaining issue in question routing.**

## 23 December 2026 – Improving memory and document search

Today, I continued working on an important part of CHETTAN: making sure it searches for useful information and does not bring unrelated information into an answer.

### Improving memory search

I worked on the rules that decide when CHETTAN should search its saved memories.

- Added a check to avoid searching long-term memory when a general question does not need it.
- Adjusted the similarity threshold used to decide whether a saved memory is relevant.
- Improved the routing of project-related questions so they are more likely to search project memories instead of searching every category.

The updated project-question router passed **7 out of 7 unit tests** and **4 live question checks**. Earlier routing checks also passed 6 test cases.

### Improving document search (RAG)

I also worked on how CHETTAN searches information from PDF documents.

RAG is a method where the assistant first looks for relevant information in documents and then uses that information to help prepare an answer.

The changes included:
- Filtering out document sections that are too far from the question in meaning.
- Asking the model to base its answer on the information retrieved from the document.
- Showing the similarity distance so I can inspect why a document section was selected.
- Adding a second relevance check using the local Qwen model to judge whether a retrieved section is actually useful for the question.

I also added a check to decide whether a question needs a PDF search in the first place.

### What the tests showed

The relevance checks produced mixed results:
- A question about RAG passed **3 out of 3** checks.
- A question about how CHETTAN was built passed **2 out of 3**.
- A question about its memory system passed **1 out of 3**.

This showed that the relevance-checking approach is promising, but it is not reliable enough yet. Some answers were still unsupported or repetitive.

The Python syntax checks passed after the code changes. This confirms that the files could be parsed, but it does not prove that every feature works correctly in normal use.

### What I learned

- A search result can look similar to a question but still not contain the information needed to answer it.
- A similarity score is useful, but it should not be the only way to decide whether a document section is relevant.
- Asking the AI model to check retrieved information can add another quality check, but that check can also make mistakes.
- Tests help reveal where a feature works and where it still needs improvement.

### What I want to do next

- Improve the relevance checks for questions about CHETTAN's memory system.
- Reduce answers that repeat information or make claims not supported by retrieved content.
- Test memory and PDF retrieval with more varied questions.
- Keep checking the complete question-to-answer flow, not just whether the code runs.

**Today's focus was improving how CHETAN chooses information from memory and PDFs. Some tests improved, but the results also showed that retrieval quality and answer grounding still need more work.**

## 24 December 2026 – Adding project-specific routing and testing feature awareness

Today, I worked on making CHETTAN recognise what kind of information a question is asking for, instead of sending every question through the same search process.

### Adding a route for architecture questions

I added a separate route for questions about CHETTAN's technical architecture.

For example, when I ask how CHETTAN is structured, it can use the dedicated `project_architecture.md` document rather than searching PDF files or project memories unnecessarily.

The new architecture route passed a Python syntax check and **6 routing tests**.

### Testing what CHETTAN knows about its features

I also tested whether CHETTAN could correctly answer questions about its own capabilities and planned features.

The checks covered:
- Whether the video-processing database was available.
- Whether long-term memory storage was available.
- Whether the embedding model was available.
- Whether video-related interaction worked.
- Whether general questions about the video database were handled correctly.
- Whether voice support was available.

Most of the initial checks passed, but the voice-support test exposed a problem: CHETTAN answered as if voice support was available, even though it is still planned and not implemented.

### Fixing feature-status answers

I investigated how CHETTAN was reading project information and identifying feature status.

I corrected issues involving the document path and how the status information was interpreted. After that, checks correctly identified:
- Voice interaction as **planned / not available yet**.
- A video capability as **not documented**, rather than claiming that it existed.

The PDF retrieval, embedding-model and Raspberry Pi planned-feature checks also passed during the follow-up testing.

### Issue still open

A later test about the video-processing database exposed another problem. CHETTAN did not consistently match the question to the correct feature information.

This means its feature-matching and routing logic still needs improvement. I have not marked this issue as fixed.

### What I learned

- Different questions may need different information sources. A question about architecture should not always trigger a PDF or memory search.
- An AI assistant must distinguish between a feature that is available, one that is planned and one that has not been documented.
- A confident answer is not necessarily a correct answer. The voice test showed why feature claims need to be checked against project records.
- Passing a few tests does not mean the whole feature is reliable. Each new test can reveal another gap.

### What I want to do next

- Fix the feature-matching issue found in the video-processing database test.
- Add more tests for available, planned and undocumented features.
- Make sure CHETTAN does not claim that a planned feature is already working.
- Continue testing the full question-routing process.

**Today's focus was helping CHETTAN choose the right project information and describe its capabilities accurately. The architecture route passed its tests, but feature matching still has an issue to fix.**

## 29 December 2026 – Investigating architecture-question routing

Today, I continued testing whether CHETTAN can find the correct information when asked about its own architecture and features.

### Updating the architecture reference

I replaced the contents of `project_architecture.md` so that CHETTAN has a clearer reference for questions about how the project is built.

### What the validation tests showed

The architecture checks produced mixed results:

- **2 checks passed.**
- **2 checks failed.**
- The empty-PDF fallback behaved as expected.
- The voice-support check correctly identified voice as planned, not currently available.

Two problems stood out:

- A question about `chettan_memory` was routed to project-memory search instead of the architecture information.
- When asked to verify information from a PDF, CHETTAN gave an explanation involving SQLite that was not supported by the retrieved document.

These failures show that CHETTAN can still choose the wrong information source or add details that the source does not support.

### Investigating the routing logic

I reviewed the question-routing function in `main.py` (which is currently around 1,055 lines).

I identified a possible routing-only change: expand the architecture-related keywords and give the architecture route priority over project-memory routing for relevant questions.

This was only investigated and proposed today. **The code change has not yet been made, and it has not been tested.**

### What I learned

- A document can contain the right information, but CHETTAN still needs to select that document for the right question.
- A response must be supported by the retrieved source; the model should not fill gaps with assumptions.
- A passing fallback or feature-status check does not mean the complete routing process is reliable.
- It is important to separate a proposed fix from a change that has actually been implemented and tested.

### What I want to do next

- Update the routing rules so architecture questions are not incorrectly sent to project-memory search.
- Test the routing change with questions such as `chettan_memory`.
- Fix the unsupported SQLite explanation in PDF-based answers.
- Repeat the architecture validation checks and record the results.
- Continue checking that planned features, such as voice support, are never described as already available.

**Today's focus was investigating architecture routing and answer accuracy. The architecture reference was updated, but validation exposed routing and source-grounding problems. The proposed code fix is still pending.**

## Where I am now

CHETTAN has gradually evolved from a basic local chatbot into a project exploring conversation history, persistent memory and information retrieval.

Some parts are working, while others still need testing and improvement.

I also realised that getting a response from an AI model is only one part of building an AI product.

I need to understand how reliable its responses are, whether it remembers the right things and how to prevent it from storing information unnecessarily.

## What I want to explore next

- Improve memory classification.
- Make memory retrieval more reliable.
- Understand and evaluate RAG properly.
- Test how well different local models perform.
- Explore voice interaction.
- Gradually explore project-document understanding, coding help and task execution.
- Eventually experiment with running CHETTAN on a Raspberry Pi.

---

*This is an ongoing journal. I'll keep updating it as I build, experiment, make mistakes and learn new things.*
