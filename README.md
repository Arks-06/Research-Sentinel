# Deep Research Sentinel

An **Autonomous AI Agent System** that performs asynchronous deep web research. 

Unlike standard conversational chatbots that provide shallow, immediate answers, this system employs a **Map-Reduce Agentic Workflow**. It accepts a research topic via an API, plans a comprehensive search strategy, executes multiple parallel web searches in the background, and synthesizes a professional "State of the Art" Markdown report.

---

## System Architecture

The system decouples the **API Request** from the **Agent Execution** using FastAPI Background Tasks to ensure the server remains responsive during long-running LLM calls.

```
graph structure(Top Down)
    User[Client / API Caller] -->|POST /start-research| FastAPI[FastAPI Server]
    FastAPI -->|1. Create PENDING Job| DB[(jobs.db SQLite)]
    FastAPI -->|2. Return job_id| User
    FastAPI -->|3. Spawn Task| Worker[Background Worker]
    Worker -->|4. Update to RUNNING| DB
    Worker -->|5. Hand-off| Orchestrator[research_agent.py]
    
    subgraph Agentic Workflow [Map-Reduce Execution]
        Orchestrator -->|Map| Planner[Planner Agent]
        Planner -->|Generate Qs| Loop[Research Loop]
        Loop -->|Query| Search[Researcher Agent]
        Search <-->|DuckDuckGo| Web((Internet))
        Loop -->|Reduce| Writer[Writer Agent]
    end
    
    Writer -->|6. Raw Text| IO[file_manager.py]
    IO -->|7. Save .md| Disk[reports/ Directory]
    Worker -->|8. Mark COMPLETED| DB
```

## Project Structure

```
RESEARCH_SENTINEL/
├── main.py                 # API Gateway (Endpoints & Background Tasks)
├── research_agent.py       # The Agent Logic (Planner, Researcher, Writer)
├── database.py             # SQL Logic for job tracking
├── file_manager.py         # File I/O operations for saving/reading reports
├── reports/                # Directory where generated .md files are saved
│   ├── report_6ad06968.md  
│   └── ...
├── jobs.db                 # SQLite database tracking agent statuses
├── pyproject.toml          # Project metadata and build system configuration
├── uv.lock                 # Locked dependency versions for reproducible builds
├── requirements.txt        # Standard pip dependencies list
└── .env                    # Environment variables (API Keys)
```

## Key Features

* **Asynchronous API:** Non-blocking endpoints built with **FastAPI** to handle long-running AI workflows.

* **Agentic Orchestration:**

    * **Planner Agent:** Deconstructs vague topics into highly specific, search-friendly sub-questions.

    * **Researcher Agent:** Iterates through sub-questions, gathering real-time facts, dates, and links via DuckDuckGo.

    * **Writer Agent:** Synthesizes disparate research notes into a cohesive, professional Markdown report.

* **State Management:** Tracks the complete job lifecycle ( `PENDING` → `RUNNING` → `COMPLETED` / `FAILED` ) using an embedded **SQLite** database.

* **Persistent Storage:** Automatically saves final generated reports to disk for later retrieval via the API.

## 🛠️ Tech Stack

* **Core Framework:** Python 3.10+, FastAPI, Uvicorn
* **Package Manager:** `uv` (Fast Python package installer)
* **AI Orchestration:** Phidata
* **LLM Engine:** Llama 3.3 70B (via Groq Inference Engine)
* **Tools:** DuckDuckGo Web Search, SQLite3

# ⚡ Setup & Installation

This project uses [uv](https://github.com/astral-sh/uv) for blazing-fast dependency management.

### 1. Clone the Repository

```
git clone [https://github.com/YOUR_USERNAME/research-sentinel.git](https://github.com/YOUR_USERNAME/research-sentinel.git)
cd research-sentinel
```

### 2. Configure Environment Variables

Create a [.env] file in the root directory and add your Groq API key:
```Ini, TOML
GROQ_API_KEY=gsk_your_groq_api_key_here
```

### 3. Install Dependencies
```bash
# Create a virtual environment and install via uv
uv venv
source .venv/bin/activate  # On Windows use: .venv\Scripts\activate
uv pip install -r requirements.txt
```

# API Usage Guide

### 1. Start the Server

Run the FastAPI application locally:

```bash
uvicorn main:app --reload
```
Access the interactive Swagger UI documentation at: http://127.0.0.1:8000/docs

## 2. Start a Research Job

Trigger the background worker to start researching a topic.

* **Endpoint:** `POST /start-research`
* **Query Parameter:** `topic="Advancements in Quantum Cryptography"`
* **Response:**

```json
{
  "status": "Job started",
  "job_id": "6ad06968",
  "message": "Check your terminal logs!"
}
```

## 3. Check Job Status

Poll the server to check if the background agent has finished working.

* **Endpoint:** `GET /status/{job_id}`
* **Response (In Progress):** `{"id": "6ad06968", "topic": "...", "status": "RUNNING", "result": null}`
* **Response (Done):** `{"id": "6ad06968", "topic": "...", "status": "COMPLETED", "result": "reports/report_6ad06968.md"}`

---

## 4. Download the Report

Retrieve the final, synthesized Markdown document.

* **Endpoint:** `GET /report/{job_id}`
* **Response:** Returns a JSON payload containing the full markdown `content` string, ready to be rendered by a frontend application.