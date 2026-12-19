# CHETTAN — AI Experiments & Evaluation

**Version:** 1.0  
**Status:** Evaluation Plan — Initial Baseline Pending

## 1. Purpose

This document records AI experiments conducted during CHETTAN's development.

The objective is to evaluate the quality, reliability and performance of the AI components rather than assuming that a working model integration means the product works well.

The experiments focus on:

- Memory classification accuracy.
- Memory retrieval relevance.
- Response quality.
- User consent compliance.
- Model performance.
- RAG response quality.

## 2. AI Components Under Evaluation

| Component | Technology | Responsibility |
|---|---|---|
| Language model | Qwen 2.5 | Classification and response generation |
| LLM runtime | Ollama | Local model execution |
| Embedding model | nomic-embed-text | Text embedding generation |
| Vector database | ChromaDB | Semantic retrieval |
| Application | Python | AI workflow orchestration |

**Model configuration note:** The current repository code references `qwen2.5:1.5b`. The actual installed model configuration must be confirmed before recording experimental results.

## 3. Experiment 1 — Memory Classification

### Objective

Determine whether CHETTAN correctly identifies information that should be stored as long-term memory.

### Hypothesis

A structured classification prompt can help a local LLM distinguish personal information, project information, general conversations and uncertain statements.

### Test Categories

| Category | Example Input | Expected Classification |
|---|---|---|
| PERSONAL | I prefer simple English. | PERSONAL |
| PERSONAL | I am an Android developer. | PERSONAL |
| PROJECT | CHETTAN uses Python and Ollama. | PROJECT |
| PROJECT | CHETTAN needs voice interaction. | PROJECT |
| CONVERSATION | What is machine learning? | CONVERSATION |
| UNCERTAIN | Maybe I will build an AI application someday. | UNCERTAIN |

### Evaluation Metrics

- Classification accuracy.
- Precision and recall for PERSONAL and PROJECT.
- Incorrect memory classification rate.

### Proposed Success Target

At least 90% classification accuracy on a labelled test dataset.

### Current Status

Classification logic and prompt are present in the prototype. Formal evaluation is pending.

## 4. Experiment 2 — Memory Consent

### Objective

Verify that CHETTAN does not save personal or project information without explicit user approval.

### Hypothesis

An approval-based workflow can give users control over long-term memory storage.

### Test Scenarios

| Scenario | Expected Result |
|---|---|
| User approves memory | Memory is saved |
| User rejects memory | Memory is not saved |
| User provides duplicate information | Duplicate is not saved |
| Classification is UNCERTAIN | No automatic memory storage |
| User asks a question | Question is not automatically stored as a long-term memory |

### Evaluation Metric

Consent compliance rate.

### Proposed Success Target

100% of test cases must respect the user's approval or rejection.

### Current Status

Approval workflow is implemented in the current prototype. Formal testing is pending.

## 5. Experiment 3 — Semantic Memory Retrieval

### Objective

Evaluate whether CHETTAN can retrieve relevant memories using meaning rather than exact keywords.

### Hypothesis

Embedding-based retrieval can identify relevant memories even when the user's query uses different wording.

### Example

Stored memory:

"The user is developing a personal AI assistant using Python and Ollama."

Test query:

"What technology am I using for my assistant?"

Expected result:

CHETTAN retrieves the relevant project memory.

### Evaluation Metrics

- Precision@K.
- Recall@K.
- Human-judged relevance.
- Retrieval latency.

### Proposed Success Target

At least 80% of retrieved results should be judged relevant in a manually reviewed test set.

### Current Status

ChromaDB-based semantic retrieval is implemented. Retrieval quality evaluation is pending.

## 6. Experiment 4 — RAG Response Quality

### Objective

Evaluate whether CHETTAN uses retrieved document information correctly when answering questions.

### Hypothesis

Providing relevant document chunks as context should improve answers to questions about the stored knowledge library.

### Test Scenarios

1. Ask a question whose answer exists in the document library.
2. Ask a question whose answer is not available in the documents.
3. Ask a question where retrieved information is only partially relevant.
4. Ask a question that could lead to an unsupported answer.

### Evaluation Metrics

- Answer correctness.
- Context relevance.
- Faithfulness to retrieved sources.
- Unsupported claim rate.

### Proposed Success Target

At least 80% of test answers should be judged correct and adequately supported by the available context.

### Current Status

The retrieval and prompt-construction workflow exists in the current code. Formal answer-quality evaluation is pending.

## 7. Experiment 5 — Model Performance

### Objective

Understand the trade-off between model response quality and local hardware requirements.

### Hypothesis

A smaller local model may provide acceptable functionality while consuming fewer computing resources.

### Evaluation Parameters

- Model response time.
- Memory consumption.
- CPU utilisation.
- Classification accuracy.
- Response quality.

### Proposed Model Comparison

| Model | Evaluation Status |
|---|---|
| Qwen 2.5 1.5B | Current repository configuration |
| Qwen 2.5 3B | Candidate for comparison |
| Other lightweight models | Future evaluation |

### Current Status

Model comparison is pending. No performance winner has been established.

## 8. Experiment Tracking Template

Every experiment should be recorded using the following structure:

| Field | Description |
|---|---|
| Experiment ID | Unique experiment identifier |
| Date | Date of experiment |
| Objective | What are we testing? |
| Model | Model and version |
| Test Dataset | Inputs used |
| Expected Result | Desired outcome |
| Actual Result | Observed outcome |
| Metrics | Measured performance |
| Observation | What did we learn? |
| Decision | What should change? |

## 9. Product Decisions Based on Experiments

Experimental results should influence product decisions.

Examples:

- Poor classification accuracy may require prompt improvements or model changes.
- Poor retrieval relevance may require embedding or chunking improvements.
- Slow responses may require model optimisation.

