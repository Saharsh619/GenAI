# 📚 AI Book Assistant

An AI-powered book recommendation system that helps users discover books on any topic.

The user enters a topic such as **Python, Machine Learning, Artificial Intelligence, or Deep Learning**. The AI searches Google Books and recommends relevant books based on the retrieved information.

## 🚀 Project Overview

This project uses:

- **Python** – Main programming language
- **LangChain** – Framework to connect the AI model with tools
- **Ollama** – Runs the AI model locally
- **Qwen2.5 3B** – AI model used for generating recommendations
- **Google Books API** – Retrieves book information
- **python-dotenv** – Loads the API key securely

## ⚙️ How It Works

```text
User enters a topic
        |
        v
      llm.py
        |
        v
 Qwen2.5 receives the request
        |
        v
 AI decides to call the search tool
        |
        v
    book_tool.py
        |
        v
    book_search.py
        |
        v
   Google Books API
        |
        v
 Book information is retrieved
        |
        v
 Qwen2.5 generates recommendations
        |
        v
 Recommendations displayed to user
```

## 📁 Project Structure

```text
AI_Book_Assistant/
│
├── .venv/
│
├── .env
│
├── book_search.py
│
├── book_tool.py
│
├── llm.py
│
├── README.md
│
└── .gitignore
```

### File Description

| File | Description |
|---|---|
| `book_search.py` | Searches Google Books API and retrieves book details |
| `book_tool.py` | Converts the book search function into a LangChain tool |
| `llm.py` | Connects the AI model with the book search tool and generates recommendations |
| `.env` | Stores the Google Books API key |
| `.venv` | Contains the project's virtual environment |
| `README.md` | Contains project documentation |
| `.gitignore` | Prevents sensitive and unnecessary files from being uploaded to GitHub |

## 🛠️ Installation and Setup

### Step 1: Install Python

Download and install Python from:

https://www.python.org/downloads/

Verify installation:

```powershell
python --version
```

### Step 2: Install Ollama

Download Ollama from:

https://ollama.com/

Install it on your computer.

### Step 3: Download the AI Model

Open the VS Code terminal and run:

```powershell
ollama pull qwen2.5:3b
```

Verify the model:

```powershell
ollama list
```

### Step 4: Create a Virtual Environment

Navigate to the project folder:

```powershell
cd AI_Book_Assistant
```

Create the virtual environment:

```powershell
python -m venv .venv
```

Activate it:

```powershell
.\.venv\Scripts\Activate.ps1
```

After activation, the terminal should display:

```text
(.venv) PS C:\...
```

### Step 5: Install Required Libraries

Run:

```powershell
pip install langchain langchain-ollama requests python-dotenv
```

## 🔑 Google Books API Setup

This project uses Google Books API to retrieve book information.

### Step 1: Open Google Cloud Console

https://console.cloud.google.com/

### Step 2: Create a Google Cloud Project

Create a new project or select an existing one.

### Step 3: Enable Google Books API

Search for **Books API** in the API Library and enable it.

### Step 4: Create an API Key

Navigate to:

APIs & Services → Credentials → Create Credentials → API Key

Copy your API key.

### Step 5: Create the `.env` File

Create a `.env` file in the root project directory.

Add:

```env
GOOGLE_BOOKS_API_KEY=YOUR_ACTUAL_API_KEY
```

Replace `YOUR_ACTUAL_API_KEY` with your Google Books API key.

**Important:** Never upload your real API key to GitHub or share it publicly.

## ▶️ Running the Project

Make sure:

- Python is installed.
- Ollama is running.
- Qwen2.5 3B is downloaded.
- The virtual environment is activated.
- The Google Books API key is configured.

Run the application:

```powershell
python llm.py
```

The application will ask you to enter a topic.

### Example

```text
Enter a book topic: Machine Learning
```

The AI Book Assistant will search Google Books and generate recommendations.

You can enter any topic, such as:

```text
Python
Deep Learning
Artificial Intelligence
Data Science
Web Development
Computer Vision
```

## 🧠 Understanding Tool Calling

Tool calling allows an AI model to request the execution of a specific function.

In this project:

1. The user enters a topic.
2. Qwen2.5 receives the user's request.
3. The AI decides to use the `search_google_books` tool.
4. LangChain executes the tool.
5. The tool calls Google Books API.
6. Google Books returns book information.
7. The retrieved data is passed back to the AI.
8. The AI generates book recommendations.

The AI does not directly access the API. The Python application executes the tool on the AI's behalf.

## 📦 Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| LangChain | LLM and tool integration |
| Ollama | Local AI model execution |
| Qwen2.5 3B | AI reasoning and recommendations |
| Google Books API | Book data retrieval |
| Requests | API communication |
| python-dotenv | Environment variable management |

## 🐛 Troubleshooting

### 1. API Key Not Found

Check whether:

- `.env` exists in the project root.
- The variable name is `GOOGLE_BOOKS_API_KEY`.
- The API key is valid.

### 2. Model Not Found

Run:

```powershell
ollama pull qwen2.5:3b
```

### 3. ModuleNotFoundError

Activate the virtual environment and install dependencies:

```powershell
.\.venv\Scripts\Activate.ps1
pip install langchain langchain-ollama requests python-dotenv
```

### 4. Tool Calling Not Supported

Make sure the model configured in `llm.py` is:

```python
model="qwen2.5:3b"
```

The model must support tool calling.

### 5. API Rate Limit Exceeded

If Google Books API returns HTTP 429, you may have exceeded the API quota.

Wait and try again. Check your API quota in Google Cloud Console.

## 🔐 Security

Add a `.gitignore` file to your project.

```gitignore
.env
.venv/
__pycache__/
*.pyc
```

This prevents your API key and unnecessary files from being uploaded to GitHub.

## 🔮 Future Improvements

- Create a Streamlit web interface.
- Display book covers.
- Add filters for authors and ratings.
- Add a chat-based recommendation system.
- Allow users to save their favorite books.
- Improve recommendation accuracy.

## 👨‍💻 Author

**Saharsh Anand**

B.Tech Computer Science Engineering Student

Interested in Artificial Intelligence, Machine Learning, and Generative AI.

## 📌 Conclusion

The AI Book Assistant combines a locally running AI model with an external book database to provide topic-based book recommendations.

**The user enters a topic → The AI searches Google Books → The AI recommends books.**