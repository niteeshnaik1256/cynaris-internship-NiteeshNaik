# AI Capstone: Local AI Assistant with Ollama

## Project Overview

Building a locally running AI assistant using Python and Ollama.

## Technologies

- Python
- Ollama
- Llama 3.2
- Pandas
- LangChain
- ChromaDB
- SQLite
- Streamlit

## Current Progress

Week 1 - Day 1: Environment Setup

## Day 2 – Explore Codebase Structure

### Project Architecture

The project follows a modular Python architecture. Different components are separated into individual packages to improve maintainability, scalability and code reusability.

### Folder Structure

```text
AI_Capstone_LocalAI_Assistant_with_Ollama/
│
├── app/                # Main application source code
│   ├── core/           # Core application logic
│   ├── llm/            # Ollama and LLM integration
│   └── memory/         # Conversation memory management
│
├── data/               # Dataset storage
│   └── sample/         # Sample datasets
│
├── tests/              # Application testing
├── docs/               # Technical documentation
│
├── .venv/              # Python virtual environment
├── .gitignore          # Git exclusion rules
└── README.md           # Project documentation
```

### Main Entry Point

`app/main.py`

Responsible for starting the Local AI Assistant and handling user input.

### Important Python Modules

| Module | Responsibility |
|---|---|
| app/main.py | Application entry point |
| app/llm/ollama_client.py | Communicates with the Ollama API |
| app/config.py | Manages model and application configuration |

### Configuration

The `app/config.py` module stores:

- Ollama model name.
- Ollama API endpoint.
- AI assistant system prompt.

### Application Execution Flow

User Input → Main Application → Ollama Client → Ollama API → Llama 3.2 → AI Response

### Concepts Learned

1. Python modules and packages.
2. Application entry points.
3. Separation of concerns.
4. Functions and imports.
5. Configuration management.
6. Modular application architecture.