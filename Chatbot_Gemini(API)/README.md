# 🤖 Gemini AI Chatbot

A simple AI-powered chatbot built using **Python** and **Google Gemini API**. It allows users to interact with Google's Gemini AI through a terminal interface and receive intelligent, real-time responses.

## 🚀 Features

- Interactive terminal-based chatbot
- Powered by Google Gemini AI
- Real-time AI-generated responses
- Maintains conversation context
- Simple and beginner-friendly implementation
- Secure API key management using environment variables

## 🛠️ Tech Stack

- **Python**
- **Google Gemini API**
- **Google Gen AI SDK**

## 📂 Project Structure

```text
Chatbot_Gemini/
│
├── test.py
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/Chatbot-Gemini.git
```

### 2. Navigate to the Project Directory

```bash
cd Chatbot-Gemini
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate Virtual Environment

For Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Set Up Gemini API Key

Get your API key from [Google AI Studio](https://aistudio.google.com/apikey).

Set the environment variable in PowerShell:

```powershell
$env:GEMINI_API_KEY="your_api_key"
```

**Note:** Never share or upload your API key to GitHub.

### 7. Run the Chatbot

```bash
python test.py
```

## 💬 Usage

Start the chatbot and enter your questions in the terminal.

Example:

```text
Gemini Chatbot Started!
Type 'exit' to stop the chatbot.

You: What is Python?

Gemini: Python is a high-level, interpreted programming language...

You: What is Machine Learning?

Gemini: Machine Learning is a subset of Artificial Intelligence...

You: exit

Chatbot: Goodbye!
```

## 🔮 Future Improvements

- Build a web-based chatbot interface using Streamlit
- Add chat history storage
- Improve user interface
- Add voice input and output
- Support multiple AI models

## 👨‍💻 Author

**Saharsh Anand**

B.Tech Computer Science Engineering Student

Interested in Artificial Intelligence, Machine Learning, and Generative AI.

---

⭐ If you like this project, consider giving it a star!
