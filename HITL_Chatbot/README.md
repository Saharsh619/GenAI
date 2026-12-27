# LangGraph HITL Chatbot

A beginner-friendly AI chatbot built using **LangGraph, LangChain, and Ollama** that generates answers and asks for human approval before finalizing them. The chatbot supports answer revision when the human rejects the generated response.

## Overview

This project demonstrates the implementation of **Human-in-the-Loop (HITL)** in an AI workflow using LangGraph.

The chatbot generates an answer using a locally running Qwen2.5 3B model. The generated answer is presented to the user for approval. If the user rejects the answer, the LLM generates an improved version and requests approval again.

## Features

- AI-powered question answering
- Local LLM integration using Ollama
- Human approval using LangGraph's `interrupt()`
- Answer revision based on human rejection
- Conditional workflow routing
- State management using `TypedDict`
- Checkpointing using `MemorySaver`
- Interactive terminal-based interface

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Programming language |
| LangGraph | Workflow orchestration and HITL |
| LangChain | LLM integration |
| Ollama | Local LLM execution |
| Qwen2.5 3B | Language model |

## Workflow

```mermaid
flowchart TD
    A["User enters question"] --> B["Generate Answer using Qwen"]
    B --> C["Human Approval"]
    C --> D{"Approved?"}
    D -->|Yes| E["Finalize Answer"]
    D -->|No| F["Revise Answer"]
    F --> C
    E --> G["END"]
```

## Project Structure

```text
HITL_Chatbot/
│
├── .venv/
├── chatbot.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/HITL_Chatbot.git
cd HITL_Chatbot
```

Replace `YOUR_USERNAME` with your GitHub username.

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the environment.

**Windows PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

Alternatively:

```bash
pip install langgraph langchain langchain-ollama
```

### 4. Install and Run Ollama

Download Ollama from:

https://ollama.com/

Pull the Qwen2.5 3B model:

```bash
ollama pull qwen2.5:3b
```

Verify the model:

```bash
ollama list
```

### 5. Run the Chatbot

```bash
python chatbot.py
```

## Example Execution

```text
Enter your question: Explain Machine Learning.

Generated Answer:
Machine Learning is a branch of Artificial Intelligence
that enables systems to learn patterns from data.

Do you approve this answer? (yes/no): no

Generated Answer:
Machine Learning allows computers to learn from data
and make predictions without being explicitly programmed
for every task.

Do you approve this answer? (yes/no): yes

Answer approved by human!
Final Answer: Machine Learning allows computers to learn...
```

## Key LangGraph Concepts

### StateGraph

Used to define the chatbot's workflow and connect different nodes.

### Nodes

Each node represents a function that performs a specific operation.

- `generate_answer`: Generates an answer using the LLM.
- `human_approval`: Pauses the workflow and requests human approval.
- `revise_answer`: Improves the rejected answer.
- `finalize`: Completes the workflow after approval.

### Conditional Edges

Routes the workflow based on the human's decision.

- Approved → Finalize
- Rejected → Revise Answer

### interrupt()

Pauses graph execution and waits for human input.

### Command(resume=...)

Resumes the interrupted workflow with the human's approval or rejection.

### MemorySaver

Provides in-memory checkpointing to preserve graph state during interruptions.

## Future Improvements

- Add conversation history and memory
- Build a Streamlit web interface
- Add multiple approval attempts and a maximum retry limit
- Integrate external tools and APIs
- Add tool execution approval for safer AI agents
- Support multiple conversation threads

## Learning Objectives

This project helped me understand:

- LangGraph workflow design
- LLM integration with LangChain
- Human-in-the-Loop workflows
- Graph state management
- Conditional routing
- Interruptions and checkpointing

## Author

**Saharsh Anand**

B.Tech Computer Science Engineering Student

Interested in Artificial Intelligence, Machine Learning, and AI Agent Development.

---

⭐ If you find this project useful, feel free to star the repository.
