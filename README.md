# Simple LLM Chat

A small command-line chat script built with LiteLLM. It keeps conversation history in memory while the program is running.

## Setup

Create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install the dependencies:

```powershell
python -m pip install litellm python-dotenv
```

Create a `.env` file in the project directory and add your Groq API key:

```text
OPEN_API_GROQ=your_groq_api_key
```

Do not commit your `.env` file or share your API key.

## Run

```powershell
python basic_llm.py
```

Enter prompts in the terminal. Type `exit` or `quit` to end the chat; conversation history is cleared when the program exits.
