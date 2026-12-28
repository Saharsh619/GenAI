# AI MCP File Organizer

An AI-powered file organization system built using **Python, Model Context Protocol (MCP), LangChain, LangGraph, and Ollama**. The project uses a local Large Language Model (LLM) to interact with filesystem tools and organize files into category-based folders.

---

## 1. Project Overview

The AI MCP File Organizer is an AI agent that helps users manage and organize files through natural language instructions.

Instead of manually creating folders and moving files, users can interact with the agent through a terminal.

For example:

> Organize all files according to their categories.

The agent generates an organization preview, asks for user confirmation, and then moves files into the appropriate folders.

The project uses MCP (Model Context Protocol) to connect the AI agent with Python filesystem tools.

### Key Features

- List files and folders.
- Search files by filename.
- Retrieve file information.
- Calculate file statistics.
- Create new folders.
- Preview file organization.
- Organize files by extension.
- Prevent accidental overwriting of files.
- Restrict filesystem operations to the designated demo directory.
- Require user confirmation before organizing files.

---

## 2. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Ollama | Runs the LLM locally |
| Qwen2.5:3B | Local AI model |
| LangChain | AI agent framework |
| LangGraph | Agent execution and tool orchestration |
| MCP Python SDK | Connects the AI agent to filesystem tools |
| pathlib | Filesystem path handling |
| shutil | File movement |
| asyncio | Asynchronous execution |
| VS Code | Development environment |

---

## 3. Project Structure

```text
AI_MCP_File_Organizer/
│
├── .venv/
│
├── demo_files/
│   ├── sample.pdf
│   ├── image.png
│   ├── presentation.pptx
│   └── document.xlsx
│
├── mcp_server.py
├── agent.py
├── test_mcp_client.py
├── requirements.txt
└── README.md
```

### File Description

| File | Description |
|---|---|
| `mcp_server.py` | Defines the MCP server and filesystem tools |
| `agent.py` | Connects the local LLM with MCP tools |
| `test_mcp_client.py` | Tests MCP tools directly |
| `requirements.txt` | Contains project dependencies |
| `demo_files/` | Directory where file operations are performed |
| `.venv/` | Python virtual environment |

---

## 4. System Architecture

The project follows an AI agent and tool-based architecture.

```text
User
 |
 | Natural Language Request
 v
AI Agent (Qwen2.5:3B)
 |
 | LangChain / LangGraph
 v
MCP Adapter
 |
 | MCP Protocol
 v
MCP Server (mcp_server.py)
 |
 | Python Filesystem Operations
 v
demo_files/
 |
 | Actual File Operations
 v
Organized Category Folders
```

### Workflow

1. The user provides an instruction through the terminal.
2. The AI agent interprets the instruction.
3. The agent uses the appropriate MCP tool.
4. The MCP server executes the Python filesystem operation.
5. The tool returns the actual result.
6. The agent displays the result to the user.

For organization requests, the workflow includes an additional preview and confirmation step.

---

## 5. MCP Tools Implemented

The MCP server provides the following tools:

### 5.1 `list_files`

Lists files and folders present in the `demo_files` directory.

### 5.2 `get_file_info`

Retrieves information about a particular file, including:

- File name
- File extension
- File size
- Last modified date

### 5.3 `search_files`

Searches files by filename or extension.

### 5.4 `get_file_statistics`

Provides file statistics such as:

- Total number of files
- Total storage size
- File count grouped by extension

### 5.5 `create_folder`

Creates a new folder inside the designated directory.

### 5.6 `preview_organization`

Displays how files will be grouped into category folders without moving them.

### 5.7 `organize_files`

Moves files into category folders after confirmation.

The tool accepts a `confirm` parameter. The actual file movement occurs only when `confirm=True`.

---

## 6. File Categorization Logic

Files are categorized according to their extensions.

| Category | Extensions |
|---|---|
| PDFs | `.pdf` |
| Images | `.png`, `.jpg`, `.jpeg`, `.gif`, `.webp`, `.bmp` |
| PowerPoint | `.ppt`, `.pptx` |
| Excel | `.xls`, `.xlsx`, `.csv` |
| Word | `.doc`, `.docx` |
| Text | `.txt` |
| Python | `.py` |
| JavaScript | `.js` |
| Web | `.html`, `.css` |
| Videos | `.mp4`, `.mkv` |
| Audio | `.mp3`, `.wav` |
| Archives | `.zip`, `.rar` |
| Others | Unrecognized extensions |

### Example

Before organization:

```text
demo_files/
├── assignment.pdf
├── image.png
├── presentation.pptx
├── data.xlsx
└── report.pdf
```

After organization:

```text
demo_files/
│
├── PDFs/
│   ├── assignment.pdf
│   └── report.pdf
│
├── Images/
│   └── image.png
│
├── PowerPoint/
│   └── presentation.pptx
│
└── Excel/
    └── data.xlsx
```

---

## 7. Implementation Process

### Step 1: Project Setup

Created the project directory and Python virtual environment.

```powershell
mkdir AI_MCP_File_Organizer
cd AI_MCP_File_Organizer

python -m venv .venv

.venv\Scripts\Activate.ps1
```

### Step 2: Install Dependencies

Installed the required libraries.

```powershell
pip install "mcp[cli]"
pip install langchain langgraph langchain-ollama "langchain[mcp]"
```

### Step 3: Configure Ollama

Installed Ollama and downloaded the Qwen2.5:3B model.

```powershell
ollama pull qwen2.5:3b
```

The model runs locally and is accessed using LangChain's `ChatOllama`.

### Step 4: Create the MCP Server

Created `mcp_server.py`.

The MCP server was configured using the MCP Python SDK.

```python
from mcp.server import MCPServer

mcp = MCPServer("File Organizer")
```

Filesystem operations were implemented as MCP tools using the `@mcp.tool()` decorator.

### Step 5: Create the AI Agent

Created `agent.py`.

The AI agent uses:

- `ChatOllama` for the language model.
- `MCPAdapter` to connect with the MCP server.
- `create_agent` to create the LangChain agent.

The agent receives user requests and invokes the relevant MCP tools.

### Step 6: Test MCP Tools

Created `test_mcp_client.py` to directly test the MCP tools.

This helped verify whether the tools were functioning correctly independently of the AI model.

For example, the `preview_organization` tool was tested directly before troubleshooting the agent's behavior.

### Step 7: Implement File Organization

Implemented the categorization logic using:

- `pathlib` for path handling.
- `shutil.move()` for moving files.
- Extension-based category mapping.
- Collision-safe destination naming.

### Step 8: Implement Preview and Confirmation

The organization process was designed to follow this sequence:

```text
User requests organization
        |
        v
Generate organization preview
        |
        v
Display proposed file movements
        |
        v
Ask user for confirmation
        |
        v
User enters yes
        |
        v
Call organize_files(confirm=True)
        |
        v
Create category folders
        |
        v
Move actual files
        |
        v
Display execution result
```

This direct execution approach was added because the LLM could sometimes describe an operation as completed without actually invoking the tool.

---

## 8. Running the Project

### Activate the Virtual Environment

```powershell
.venv\Scripts\Activate.ps1
```

### Start the AI Agent

```powershell
python agent.py
```

### Example Interaction

```text
AI MCP File Organizer Started!
Type 'exit' to stop.

You: List all the files in demo_files.

AI: [Displays the actual files returned by list_files]

You: Organize all files by category.

Generating organization preview...

PREVIEW:
assignment.pdf -> PDFs/assignment.pdf
image.png -> Images/image.png
presentation.pptx -> PowerPoint/presentation.pptx

Do you want to move these files? (yes/no): yes

Moving files...

ORGANIZATION RESULT:
Files organized successfully!
```

To stop the agent:

```text
exit
```

---

## 9. Troubleshooting

### Issue 1: Directory Not Found

**Error:**

```text
FileNotFoundError: [WinError 3]
```

**Cause:** The configured directory name did not match the actual directory name.

**Solution:** Ensure `BASE_DIR` points to the correct directory.

```python
BASE_DIR = (Path(__file__).parent / "demo_files").resolve()
```

### Issue 2: AI Claims Files Were Organized but Files Did Not Move

**Cause:** The AI generated a response without executing the organization tool.

**Solution:** The organization flow was updated to directly invoke the MCP tool after user confirmation.

### Issue 3: Preview Tool Error

**Cause:** The directory path was incorrect or unavailable.

**Solution:** Test the tool directly through `test_mcp_client.py` and inspect the underlying exception.

### Issue 4: LangChain Beta Warning

**Warning:**

```text
LangChainBetaWarning: langchain.mcp is in beta.
```

This is a warning about the API's beta status, not necessarily a runtime error.

---

## 10. Security and Safety

The project includes several basic filesystem safeguards:

- File operations are restricted to the `demo_files` directory.
- Paths are validated using `safe_path()`.
- Existing files are not overwritten during organization.
- Destination filenames are adjusted when conflicts occur.
- Organization requires confirmation.
- The preview tool does not modify files.

These safeguards reduce the risk of accidental filesystem changes.

---

## 11. Current Limitations

- The project currently operates on files in the top-level `demo_files` directory for organization.
- File categorization is based on extensions.
- The agent uses a local 3B-parameter model, which may occasionally make incorrect tool-calling decisions.
- Undo functionality is not yet implemented.
- Duplicate detection is not yet implemented.
- The interface is terminal-based.

---

## 12. Future Enhancements

Possible future improvements include:

- Undo file organization.
- Duplicate file detection using file hashes.
- Recursive file organization.
- File content-based categorization.
- Document summarization.
- A graphical user interface using Streamlit.
- User-configurable categories.
- Automatic organization of newly added files.
- Advanced file management through additional MCP tools.

---

## 13. Learning Outcomes

Through this project, the following concepts were explored:

- Building AI agents using LangChain and LangGraph.
- Running local LLMs using Ollama.
- Understanding Model Context Protocol (MCP).
- Creating custom MCP tools.
- Connecting AI agents to external tools.
- Implementing filesystem operations using Python.
- Handling asynchronous execution.
- Debugging MCP tool invocation errors.
- Designing confirmation-based workflows.
- Implementing basic filesystem safety checks.

---

## Conclusion

The AI MCP File Organizer demonstrates how a local AI agent can interact with real-world systems using the Model Context Protocol.

By integrating Qwen2.5:3B, LangChain, LangGraph, and Python filesystem tools, the project enables users to manage files through natural language instructions while maintaining control over actual filesystem operations.

The project serves as a foundation for developing more advanced AI agents capable of interacting with applications, managing data, and automating repetitive tasks.