# Local AI Assistant with Ollama

A locally running AI assistant built using Python and Ollama. This project explores local LLM inference, prompt engineering, dataset integration, and conversational AI as part of the Cynaris AI/ML Internship.

## Project Overview

The objective is to develop a local AI assistant capable of understanding user queries and generating useful responses using locally hosted Large Language Models (LLMs).

The project uses Ollama to run language models locally, reducing dependence on cloud-based AI services.

## Objectives

- Understand the architecture of a local AI assistant.
- Integrate locally hosted LLMs using Ollama.
- Implement custom system prompts.
- Load and process datasets using Pandas.
- Generate responses using real dataset questions.
- Explore conversational memory and context management.
- Extend the assistant with Retrieval-Augmented Generation (RAG).

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Ollama | Local LLM inference |
| Llama 3.2 | Language model |
| Pandas | Dataset loading and processing |
| Requests | HTTP communication with Ollama |
| Git | Version control |
| GitHub | Source code management |

## Project Structure

```text
Ollama-Internship/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── config.py
│   ├── data_loader.py
│   ├── test_dataset.py
│   │
│   └── llm/
│       ├── __init__.py
│       └── ollama_client.py
│
├── data/
│   ├── sample_dataset.csv
│   └── test_results.csv
│
├── docs/
│
├── tests/
│
├── .gitignore
├── README.md
└── requirements.txt
```

## System Architecture

The assistant follows a simple request-response architecture.

```text
             USER
               |
               v
       +---------------+
       |  User Query   |
       +---------------+
               |
               v
       +---------------+
       |    main.py    |
       +---------------+
               |
               v
       +-------------------+
       |  Ollama Client    |
       | ollama_client.py  |
       +-------------------+
               |
               v
       +-------------------+
       |   HTTP Request    |
       |  Ollama REST API  |
       +-------------------+
               |
               v
       +-------------------+
       |    Llama 3.2      |
       |  Local Inference  |
       +-------------------+
               |
               v
       +-------------------+
       | Generated Answer  |
       +-------------------+
               |
               v
              USER
```

## Dataset Integration

A custom CSV dataset is used to test the assistant.

**Dataset:** `data/sample_dataset.csv`

It contains:

- 10 test questions.
- A custom system prompt.
- Question identifiers.
- Questions covering AI, machine learning, Python, APIs, databases, and local LLMs.

### Dataset Loading

Pandas is used to load and inspect the dataset.

```python
import pandas as pd

df = pd.read_csv("data/sample_dataset.csv")

print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

print(df.dtypes)

print(df.head())
```

### Expected Dataset Information

| Property | Value |
|---|---|
| Rows | 10 |
| Columns | 3 |
| ID | int64 |
| System Prompt | object |
| Question | object |

## Ollama Integration

Ollama provides the local inference interface.

The application communicates with Ollama through its REST API.

Default API endpoint:

```text
http://localhost:11434/api/generate
```

The application sends:

- Model name.
- System prompt.
- User question.
- Streaming configuration.

Example:

```python
payload = {
    "model": "llama3.2",
    "system": system_prompt,
    "prompt": prompt,
    "stream": False
}
```

The generated response is extracted from the API response and returned to the application.

## Running the Project

### 1. Clone the Repository

```bash
git clone git@github.com:niteeshnaik1256/cynaris-internship-NiteeshNaik.git
```

### 2. Navigate to the Project

```bash
cd cynaris-internship-NiteeshNaik
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Start Ollama

Make sure Ollama is installed and running.

Download the model if necessary:

```bash
ollama pull llama3.2
```

### 6. Run the Assistant

```bash
python -m app.main
```

### 7. Run Dataset Tests

```bash
python -m app.test_dataset
```

Generated responses are saved to:

```text
data/test_results.csv
```

## Week 1 Development Progress

| Day | Task | Implementation |
|---|---|---|
| Day 1 | Environment Setup | Python, virtual environment, Ollama and GitHub |
| Day 2 | Project Structure | Application packages and modules |
| Day 3 | Data Flow Analysis | Input, processing, output and architecture documentation |
| Day 4 | Dataset Integration | CSV dataset loading and Pandas inspection |
| Day 5 | First Assistant Outputs | Generated responses using Ollama and saved test results |

## Current Features

- Local LLM integration using Ollama.
- Custom system prompt support.
- CSV dataset loading using Pandas.
- Automated testing using 10 sample questions.
- Generated response storage in CSV format.
- Basic error handling for failed requests.

## Future Enhancements

- Conversational chatbot interface.
- Conversation history and memory.
- Streamlit-based user interface.
- Retrieval-Augmented Generation (RAG).
- Document upload and processing.
- Vector database integration.
- AI tools and agent capabilities.
- Improved evaluation and testing.

## Learning Outcomes

Through this project, the following concepts are being explored:

1. Local Large Language Model inference.
2. REST API communication.
3. System prompt engineering.
4. Dataset loading and preprocessing.
5. Python modular programming.
6. Automated LLM testing.
7. Git and GitHub workflows.

## Internship Project

**Project:** AI Capstone – Local AI Assistant with Ollama

**Organization:** Cynaris

**Domain:** Artificial Intelligence and Machine Learning

**Focus Areas:** LLM Engineering, Prompt Engineering, RAG and AI Agents.

---

*This project is being developed incrementally as part of the AI/ML internship.*