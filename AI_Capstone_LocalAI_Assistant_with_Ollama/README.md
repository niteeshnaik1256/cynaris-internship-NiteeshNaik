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

## Day 3 – Map Data Flow

### 1. Data Pipeline Overview

The Local AI Assistant follows an input-processing-output pipeline.

**Input:** User enters a text prompt through the Python application.

**Processing:** Python passes the prompt and system instructions to the Ollama API. Ollama uses the selected Llama 3.2 model to generate a response.

**Output:** The generated response is returned to Python and displayed to the user.

### 2. ASCII Data Flow Diagram

```text
             USER
               |
               |
               v
       +---------------+
       |  User Input   |
       |   (Prompt)    |
       +---------------+
               |
               v
       +---------------+
       |   main.py     |
       | Accept Input  |
       +---------------+
               |
               v
       +-------------------+
       | ollama_client.py  |
       | generate_response |
       +-------------------+
               |
               v
       +-------------------+
       | Request Payload   |
       |                   |
       | Model: Llama 3.2  |
       | System Prompt     |
       | User Prompt       |
       +-------------------+
               |
               v
       +-------------------+
       |    Ollama API     |
       | localhost:11434   |
       +-------------------+
               |
               v
       +-------------------+
       |    Llama 3.2      |
       |   Local Inference |
       +-------------------+
               |
               v
       +-------------------+
       | Generated Response|
       +-------------------+
               |
               v
       +-------------------+
       |     main.py       |
       | Display Response  |
       +-------------------+
               |
               v
              USER
```

### 3. Input, Processing and Output

| Stage | Component | Description |
|---|---|---|
| Input | User | Enters a text prompt |
| Input handling | main.py | Accepts and stores user input |
| Processing | ollama_client.py | Prepares the API request |
| Inference | Ollama | Runs the selected language model |
| Model | Llama 3.2 | Generates a response |
| Output | main.py | Displays the generated response |

### 4. Core Concepts

**Local LLM Inference**

Inference is the process of using a trained language model to generate predictions or responses from an input prompt. Ollama allows Llama 3.2 to run locally on the computer.

**System Prompts**

System prompts provide instructions that influence the behaviour, role and response style of the AI assistant.

**Conversational Context**

Conversational context refers to the previous messages and relevant information supplied to the model when generating a response. Conversation history will be implemented in a future development milestone.

### 5. Current Data Flow Limitations

- The application currently accepts text input only.
- Each request is processed independently.
- Persistent conversation memory is not implemented.
- Dataset ingestion and RAG are planned for future development.
- Tool calling is not yet implemented.

### 6. Concepts Learned

1. Input-processing-output architecture.
2. Data flow in AI applications.
3. Python functions and data passing.
4. HTTP POST requests.
5. JSON request and response handling.
6. Local LLM inference.
7. System prompts.
8. Conversational context.