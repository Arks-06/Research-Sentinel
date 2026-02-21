# Deep Research Sentinel

An **Asynchronous Autonomous Agent** that performs deep web research while you sleep.

Unlike standard chatbots that give shallow answers immediately, this system uses a **Map-Reduce Agentic Workflow**. It accepts a research topic, plans a strategy, executes multiple parallel searches in the background, and synthesizes a professional "State of the Art" report saved to disk.

---

## Architecture

The system decouples the **Request** from the **Execution** using FastAPI Background Tasks.

```mermaid
graph LR
    User[User API] ->|POST /start| Server[FastAPI Server]
    Server ->|Instant Reply| User
    Server ->|Spawns| Worker[Background Worker]
    Worker ->|1. Plan| Planner[Planner Agent]
    Planner ->|2. Loop| Search[Search Agent]
    Search ->|DuckDuckGo| Web((Internet))
    Search ->|3. Synthesize| Writer[Writer Agent]
    Writer ->|Save .md| DB[(Disk & SQLite)]


## Architecture
### Asynchronous Processing: Non-blocking API built with FastAPI BackgroundTasks for heavy AI workloads.

### Agentic Planning (Map-Reduce):

Planner Agent: Breaks vague topics ("Future of AI") into specific sub-questions.

Researcher Agent: Iterates through sub-questions, gathering real-time data via DuckDuckGo.

Writer Agent: Synthesizes disparate notes into a cohesive, professional Markdown report.

### State Management: Tracks job lifecycle (PENDING → RUNNING → COMPLETED) via SQLite.

### Persistent Storage: Automatically saves generated Markdown reports to disk for later retrieval.