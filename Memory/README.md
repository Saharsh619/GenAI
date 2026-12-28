# AI Memory Chatbot Projects

## Overview

This project explores how AI chatbots can remember information using two types of memory:

1. **Short-Term Memory** – Remembers the ongoing conversation.
2. **Long-Term Memory** – Stores important information permanently using SQLite.

The projects use Python, LangChain, Ollama, and the Qwen2.5:3B language model.

The main objective is to understand how memory makes AI chatbots more conversational, personalized, and useful.

---

# 1. Short-Term Memory Chatbot

## What is Short-Term Memory?

Short-Term Memory allows an AI chatbot to remember previous messages during the current conversation.

Without memory, the AI receives only the latest user message and cannot understand the previous context.

For example:

**Without Memory:**

```text
User: My name is Saharsh.
AI: Nice to meet you!

User: What is my name?
AI: I don't know your name.
```

**With Short-Term Memory:**

```text
User: My name is Saharsh.
AI: Nice to meet you!

User: What is my name?
AI: Your name is Saharsh.
```

## How We Implemented It

We used a Python list named `chat_history` to store messages.

LangChain message classes were used:

- `HumanMessage` – Stores user messages.
- `AIMessage` – Stores AI responses.

The chatbot sends the conversation history to the Qwen model whenever the user enters a new message.

### Implementation

```python
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage, AIMessage

llm = ChatOllama(
    model="qwen2.5:3b",
    temperature=0
)

chat_history = []

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Goodbye!")
        break

    chat_history.append(
        HumanMessage(content=user_input)
    )

    response = llm.invoke(chat_history)

    chat_history.append(
        AIMessage(content=response.content)
    )

    print("AI:", response.content)
```

## Why We Used Short-Term Memory

- To maintain conversational context.
- To answer follow-up questions.
- To make conversations more natural.
- To understand how chat history is passed to an LLM.

## Limitation

Short-Term Memory is stored in the Python program's RAM.

When the program is closed, the conversation history is lost.

---

# 2. Long-Term Memory Chatbot Using SQLite

## What is Long-Term Memory?

Long-Term Memory allows an AI chatbot to store information permanently and retrieve it in future conversations.

Unlike Short-Term Memory, the information remains available even after restarting the chatbot.

For example:

```text
User: /remember My name is Saharsh.
AI: Memory saved!

User: /remember I am studying B.Tech CSE.
AI: Memory saved!
```

After restarting the chatbot:

```text
User: What is my name?
AI: Your name is Saharsh.

User: What am I studying?
AI: You are studying B.Tech CSE.
```

## How We Implemented It

We used SQLite, a lightweight relational database that stores data in a local database file.

The database file is:

```text
memory.db
```

We created a table named `memories`.

### Database Structure

| Column | Description |
|---|---|
| `id` | Unique ID for each memory |
| `memory` | Stores the actual memory text |
| `created_at` | Stores the timestamp when the memory was created |

### Example Data

| id | memory | created_at |
|---:|---|---|
| 1 | My name is Saharsh. | Timestamp |
| 2 | I am studying B.Tech CSE. | Timestamp |

## Why We Used SQLite

- It is lightweight and easy to use.
- It does not require a separate database server.
- It stores data permanently on the local system.
- It supports SQL queries.
- It is suitable for small AI applications and prototypes.

## Database Implementation

We created a separate file named `memory.py` to manage database operations.

### Functions Used

**1. `create_database()`**

Creates the database and the `memories` table if they do not already exist.

**2. `save_memory(memory)`**

Stores a new memory in the database using an SQL `INSERT` statement.

**3. `get_memories()`**

Retrieves all stored memories using an SQL `SELECT` statement.

### SQL Table Creation

```sql
CREATE TABLE IF NOT EXISTS memories (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    memory TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

## Connecting SQLite with the AI Chatbot

We integrated SQLite with the Qwen model using LangChain.

The chatbot performs the following operations:

1. Loads existing memories from SQLite.
2. Receives the user's message.
3. Retrieves saved memories from the database.
4. Adds the memories to the system prompt.
5. Sends the system prompt and conversation history to Qwen.
6. Generates a response using the available context.

We also implemented commands to interact with the memory system.

| Command | Function |
|---|---|
| `/remember <information>` | Saves a new memory |
| `/memories` | Displays all saved memories |
| `exit` | Closes the chatbot |

In this version, memory storage is manual. The user explicitly decides which information should be saved.

---

# 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Ollama | Runs the LLM locally |
| Qwen2.5:3B | Generates AI responses |
| LangChain | Connects the model with messages and conversation history |
| SQLite | Stores long-term memories |
| SQL | Performs database operations |
| VS Code | Development environment |
| Python Virtual Environment | Isolates project dependencies |

---

# 4. Project Architecture

```text
                  USER
                   |
                   v
            AI CHATBOT
                   |
          +--------+--------+
          |                 |
          v                 v
   SHORT-TERM MEMORY   LONG-TERM MEMORY
     Python List          SQLite
          |                 |
          v                 v
 Conversation History   memory.db
          |                 |
          +--------+--------+
                   |
                   v
             Qwen2.5:3B
                   |
                   v
             AI RESPONSE
```

---

# 5. Project Structure

## Short-Term Memory Project

```text
Short_Term_Memory_Bot/
│
├── .venv/
├── main.py
└── requirements.txt
```

## Long-Term Memory Project

```text
Long_Term_Memory_Bot/
│
├── .venv/
├── main.py
├── memory.py
├── test_memory.py
├── view_database.py
└── memory.db
```

---

# 6. How to Run the Projects

## Requirements

- Python
- Ollama
- Qwen2.5:3B model
- VS Code

Download the model using:

```powershell
ollama pull qwen2.5:3b
```

Install dependencies:

```powershell
pip install langchain-ollama
```

Activate the virtual environment:

```powershell
.venv\Scripts\Activate.ps1
```

Run the chatbot:

```powershell
python main.py
```

---

# 7. Short-Term vs Long-Term Memory

| Feature | Short-Term Memory | Long-Term Memory |
|---|---|---|
| Storage | Python List | SQLite Database |
| Persistence | Temporary | Permanent |
| Survives restart | No | Yes |
| Stores conversation | Yes | Stores selected facts |
| Retrieval | Chat history | Database query |
| Implementation | `chat_history` | `memory.py` |
| Purpose | Conversational context | Persistent personalization |

---

# 8. What We Learned

Through these projects, we learned:

- How to connect a local LLM with Python using Ollama.
- How to use LangChain to send messages to an LLM.
- How to maintain conversational context.
- How Short-Term Memory works in AI chatbots.
- How to create and manage an SQLite database.
- How to perform SQL `INSERT` and `SELECT` operations.
- How to store information permanently.
- How to retrieve saved information and include it in an AI prompt.
- How to separate database logic from chatbot logic.

---

# 9. Future Improvements

The chatbot can be further improved by implementing:

- Automatic memory extraction using an LLM.
- Memory deletion and updating.
- Relevant memory retrieval instead of loading all memories.
- User-specific memory storage.
- Semantic search using vector databases.
- Memory summarization to reduce token usage.
- Integration of Short-Term and Long-Term Memory into a single chatbot.

---

## Conclusion

These projects demonstrate the fundamentals of memory in AI chatbots.

Short-Term Memory helps the chatbot understand the ongoing conversation, while Long-Term Memory allows it to retain important information across sessions.

By combining Python, LangChain, Ollama, and SQLite, we created a basic foundation for building personalized AI assistants with persistent memory.
