# AI Agent Chatbot 🤖

A tool-enabled AI chatbot built using **Python, LangChain, LangGraph, and Ollama**. The chatbot uses the Qwen2.5:3B language model and can perform mathematical calculations, search Wikipedia, and search the web for information.

## 🚀 Features

- **AI-powered Conversations:** Uses the Qwen2.5:3B LLM through Ollama.
- **Calculator Tool:** Performs mathematical calculations.
- **Wikipedia Search:** Retrieves information about people, places, and topics.
- **Web Search:** Searches the internet for recent information, news, and general queries using DuckDuckGo.
- **Tool Calling:** The AI agent decides which tool to use based on the user's query.
- **Terminal Interface:** Interact with the chatbot directly through the command line.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| LangChain | Integrates the LLM with tools |
| LangGraph | Creates and manages the AI agent workflow |
| Ollama | Runs the local language model |
| Qwen2.5:3B | Language model |
| DuckDuckGo Search | Web search functionality |
| Wikipedia API | Wikipedia information retrieval |

## 📂 Project Structure

```text
AI_Agent_Chatbot/
│
├── .venv/              # Python virtual environment
├── agent.py            # Main AI agent and chatbot loop
├── tools.py            # Calculator, Wikipedia, and web search tools
├── test_tools.py       # Tool testing
├── test_search.py      # Web search testing
├── requirements.txt    # Project dependencies
└── README.md           # Project documentation
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/AI_Agent_Chatbot.git
cd AI_Agent_Chatbot
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

For Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Install and configure Ollama

Download Ollama from:

https://ollama.com/

Pull the Qwen2.5:3B model:

```bash
ollama pull qwen2.5:3b
```

Ensure Ollama is running before starting the chatbot.

### 6. Run the chatbot

```bash
python agent.py
```

Type `exit` to stop the chatbot.

## 🧰 Available Tools

### 1. Calculator

Performs mathematical calculations.

Example:

```text
You: Calculate 25 * 48

AI: 1200
```

### 2. Wikipedia Search

Searches Wikipedia for information about a topic.

Example:

```text
You: Search Wikipedia for Albert Einstein

AI: Albert Einstein was a theoretical physicist...
```

### 3. Web Search

Searches the internet using DuckDuckGo.

Example:

```text
You: Search the internet for the latest AI news.

AI: Here are some recent AI news results...
```

Web search results depend on internet connectivity and the availability of the search provider.

## 🧠 How It Works

1. The user enters a query through the terminal.
2. The query is sent to the AI agent.
3. The Qwen2.5:3B model processes the request.
4. The agent determines whether a tool is required.
5. If needed, the agent invokes the Calculator, Wikipedia Search, or Web Search tool.
6. The tool returns its result to the agent.
7. The LLM generates a final response.
8. The response is displayed in the terminal.

## 🎯 Learning Objectives

- Understanding AI agents and tool calling.
- Learning LangChain tool integration.
- Understanding LangGraph's agent workflow.
- Working with locally hosted LLMs using Ollama.
- Integrating external information sources.
- Building command-line AI applications.

## 🔮 Future Improvements

- Add conversation memory.
- Build a web interface using Streamlit or React.
- Add more tools such as weather, news, and database search.
- Add tool execution logs.
- Improve error handling.
- Replace the basic calculator implementation with a safer expression parser.

## 👨‍💻 Author

**Saharsh Anand**

B.Tech Computer Science Engineering  
Interested in Artificial Intelligence, Machine Learning, and AI Agents.
