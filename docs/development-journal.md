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
