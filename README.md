# TUI LLM Agent

A lightweight Terminal User Interface (TUI) agent built with Python. It leverages **LM Studio** to run local Large Language Models (LLMs) and includes a specialized module to execute Python code snippets directly from the chat.

## 🚀 Features

* **Local LLM Integration**: Connects to LM Studio via local API.
* **Real-time Streaming**: Responses are rendered as they are generated using `rich.live`.
* **Markdown Support**: Full support for bold text, lists, and tables in the terminal.
* **Code Executor**: Run Python code by starting your message with `!python`.
* **Configurable**: Easily tweak timeouts, models, and host settings via `config.json`.

---

## 📂 Project Structure

```text
tui-llm-agent/
│
├── main.py            # Application entry point & UI loop
├── agent.py           # Logic orchestrator (LLM vs Code Execution)
├── llm_client.py      # Communication with LM Studio API (Streaming)
├── tui_interface.py   # Rich-based UI components
├── code_executor.py   # Subprocess-based Python code runner
├── config.json        # Global settings and parameters
└── requirements.txt   # Project dependencies
```

---

## 🛠️ Installation & Setup

1.  **Clone the repository** (or create the folder).
2.  **Create a Virtual Environment**:
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows: .\venv\Scripts\activate
    ```
3.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```
4.  **LM Studio Configuration**:
    * Open LM Studio.
    * Start the **Local Server** (usually on port 1234).
    * Ensure the model name in `config.json` matches your loaded model.

---

## 🖥️ Usage

Run the application:
```bash
python main.py
```

* **Chat**: Just type your question and press Enter.
* **Execute Code**: Type `!python` followed by your code.
    * *Example*: `!python print("Hello from the agent!")`
* **Exit**: Type `salir`, `exit`, or `!exit`.

---

## 📦 Creating an Executable (.exe)

To bundle this application into a single executable file for Windows, follow these steps:

1.  **Install PyInstaller**:
    ```bash
    pip install pyinstaller
    ```
2.  **Build the Executable**:
    Run the following command in your terminal:
    ```bash
    pyinstaller --onefile --add-data "config.json;." --name "tui-llm-agent" main.py
    ```
3.  **Find your App**:
    The generated `.exe` will be located in the `dist/` folder. You can now run the agent from any terminal (PowerShell, CMD, Git Bash) without needing Python installed.

> [!IMPORTANT]
> Since this app uses a dynamic `config.json`, make sure the file is present or properly handled by the `get_resource_path` logic if you intend to modify it after building.

---

## ⚙️ Configuration (`config.json`)

| Key | Description |
| :--- | :--- |
| `llm_client.host` | The URL where LM Studio is running. |
| `llm_client.timeout`| Max seconds to wait for a response (useful for slower hardware). |
| `code_executor.timeout`| Max execution time for the `!python` command. |

### 🔍 Troubleshooting

| Issue | Potential Solution |
| :--- | :--- |
| **Connection Timeout** | Increase the `"timeout"` value in `config.json`. Larger models (like 24B+) need more time to process the first token on modest hardware. |
| **Connection Refused** | Ensure **LM Studio** is running and the "Local Server" is started. Check if the port in `config.json` matches the one in LM Studio (default: `1234`). |
| **Code Execution Error** | The `!python` command uses your system's default `python` alias. Make sure Python is in your system's **PATH**. |
| **Blank Responses** | Verify that a model is actually loaded in LM Studio. If no model is active, the API will return an empty or error response. |
| **Streaming Lag** | If the text appears too slow or choppy, try decreasing the `refresh_per_second` value in `main.py` or using a smaller/quantized model. |

---

### 🛠️ Future Roadmap (To-Do)

We are working to turn this into a fully-fledged **AI Terminal Workspace**. Upcoming features include:

* **File System Operations (CRUD)**:
    * `!read <path>`: Allow the agent to read and analyze local files.
    * `!write <path> <content>`: Create or overwrite files based on AI suggestions.
    * `!edit <path>`: Intelligent patching of existing files.
    * `!delete <path>`: Clean up temporary files or logs.
* **Multi-Agent Strategy**: 
    * Implementation of a "Manager" agent that delegates tasks to specialized "Coder", "Reviewer", and "Researcher" sub-agents.
    * Iterative feedback loops where the agent tests its own code and fixes errors before showing them to you.
* **Persistent Memory**: 
    * Conversation history saved in a local SQLite database or JSONL file to maintain context between restarts.
* **Enhanced TUI**:
    * Side panels for file exploration and real-time system monitoring (CPU/GPU usage).

### ⚠️ Development Notes & Best Practices

As this project evolves towards a full-featured AI Workspace, please keep the following in mind:

* **File System Safety**: When implementing the `!delete` command, **always** include a manual confirmation step in the TUI (e.g., `Are you sure? [y/N]`). We don't want the agent to accidentally hallucinate a path and wipe out critical system folders or your personal data! 😅
* **Agent Orchestration**: For the multi-agent strategy, consider using specialized frameworks like **LangGraph** or **CrewAI**. Alternatively, you can build a simple `Director` class that manages multiple `LLMAgent` instances, each with a tailored `system_prompt` (e.g., one for coding, one for testing, and one for documentation).