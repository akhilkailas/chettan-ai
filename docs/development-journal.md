# CHETTAN – Development Journal

This document records my journey of building CHETTAN, what I learned, the problems I faced and the things I still need to figure out.

I'm not an AI expert. I'm learning AI development by building a project and understanding things along the way.

## Day 1 – Getting started

I wanted to build my own personal AI assistant that could run locally on my computer instead of depending entirely on online AI services.

I decided to call it CHETTAN – Cognitive Helper for Everyday Tasks, Thinking, Automation and Navigation.

My initial idea was simple: build an assistant that could chat with me, remember useful information and eventually help me with everyday tasks.

I didn't know exactly how all the pieces would fit together, so I started learning and experimenting.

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
- Eventually experiment with running CHETTAN on a Raspberry Pi.

---

*This is an ongoing journal. I'll keep updating it as I build, experiment, make mistakes and learn new things.*
