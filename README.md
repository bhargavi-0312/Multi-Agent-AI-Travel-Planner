# VÉLUNARA | AI-Powered Multi-Agent Travel Planning System

**An intelligent travel planning platform powered by collaborative AI agents, real-time web research, and LLM-driven itinerary generation.**


### 🌐 Live Application

[**Launch VÉLUNARA →**](https://multi-agent-ai-travel-planner.streamlit.app/)

---

## 01. Overview

VÉLUNARA is an AI-powered travel planning system designed to simplify the process of researching and organizing trips through a coordinated multi-agent architecture.

Traditional travel planning requires users to independently research transportation, accommodation, and destination activities. VÉLUNARA addresses this fragmentation by assigning specialized responsibilities to autonomous AI agents that collaborate within a structured workflow.

Built with **LangGraph**, the system coordinates four specialized agents to process user requirements, retrieve relevant travel information, generate personalized itineraries, and deliver a consolidated travel plan.

The application combines language-model reasoning, external information retrieval, and persistent workflow checkpointing into a unified interface.

---

## 02. Core Capabilities

| Capability                        | Implementation            |
| --------------------------------- | ------------------------- |
| Multi-agent orchestration         | LangGraph                 |
| Flight information retrieval      | Custom flight search tool |
| Travel and accommodation research | Tavily Search API         |
| Intelligent itinerary generation  | Groq-powered LLM          |
| Agent communication               | Shared workflow state     |
| Workflow checkpointing            | PostgreSQL                |
| Interactive application interface | Streamlit                 |
| Cloud deployment                  | Streamlit Community Cloud |

### Key Highlights

- **Task-specialized agents:** Separates flight research, hotel research, itinerary generation, and final response synthesis.
- **Tool-augmented research:** Integrates external search capabilities to retrieve relevant travel information.
- **State-driven execution:** Uses LangGraph to coordinate agent execution and exchange intermediate results.
- **LLM-powered generation:** Converts travel requirements and research findings into structured itinerary recommendations.
- **Persistent checkpointing:** Integrates PostgreSQL through LangGraph's PostgreSQL checkpointer.
- **Interactive execution:** Provides a user-facing interface for submitting travel requests and viewing agent progress.

---

## 03. System Architecture

VÉLUNARA follows a modular, state-driven multi-agent architecture.

```text
                       USER
                        |
                        v
              +-------------------+
              |  STREAMLIT UI     |
              |   frontend.py     |
              +-------------------+
                        |
                        v
              +-------------------+
              |  LANGGRAPH ENGINE |
              |   Workflow State  |
              +-------------------+
                        |
          +-------------+-------------+
          |             |             |
          v             v             v
    +-----------+ +-----------+ +-------------+
    |  FLIGHT   | |   HOTEL   | |  ITINERARY  |
    |   AGENT   | |   AGENT   | |    AGENT    |
    +-----------+ +-----------+ +-------------+
          |             |             |
          v             v             v
    Flight Tool    Tavily API      Groq LLM
          |             |             |
          +-------------+-------------+
                        |
                        v
              +-------------------+
              |   FINAL AGENT     |
              | Response Synthesis|
              +-------------------+
                        |
                        v
              +-------------------+
              | CONSOLIDATED PLAN |
              +-------------------+
                        |
                        v
                       USER

              PostgreSQL Checkpointer
              (Workflow Persistence)
```

---

## 04. Agent Responsibilities

### 4.1 Flight Research Agent

**Responsibility:** Retrieve flight-related information based on the user's travel requirements.

- Processes flight-related queries.
- Invokes the custom flight search tool.
- Collects and formats the retrieved information.
- Makes flight research available to subsequent workflow stages.

### 4.2 Hotel Research Agent

**Responsibility:** Research accommodation and destination-related information.

- Uses the Tavily Search API.
- Performs web-based information retrieval.
- Extracts relevant search results.
- Returns research findings to the shared workflow state.

### 4.3 Itinerary Generation Agent

**Responsibility:** Transform travel requirements into a personalized itinerary.

- Uses a Groq-hosted language model.
- Processes the user's travel preferences.
- Uses available research context.
- Generates an organized travel itinerary.

### 4.4 Final Response Agent

**Responsibility:** Produce the consolidated travel-planning response.

- Collects outputs from preceding agents.
- Combines relevant research and generated recommendations.
- Produces the final response for the user interface.

---

## 05. Technology Stack

| Layer           | Technology                | Purpose                            |
| --------------- | ------------------------- | ---------------------------------- |
| Language        | Python                    | Application development            |
| Frontend        | Streamlit                 | Interactive web interface          |
| Agent Framework | LangGraph                 | Multi-agent workflow orchestration |
| LLM Integration | Groq                      | Language-model inference           |
| LLM Framework   | LangChain                 | Model and tool integration         |
| Web Research    | Tavily                    | External information retrieval     |
| Flight Research | Custom Python Tool        | Flight information retrieval       |
| Database        | PostgreSQL                | Workflow checkpoint persistence    |
| Database Driver | Psycopg                   | PostgreSQL connectivity            |
| Configuration   | python-dotenv             | Environment variable management    |
| Deployment      | Streamlit Community Cloud | Application hosting                |
| Version Control | Git and GitHub            | Source-code management             |

---

## 06. Repository Structure

```text
MultiAgentSystem/
│
├── frontend.py
│
├── main.py
│
├── requirements.txt
│
├── .env
│
└── tools/
    ├── tavily_tool.py
    └── flight_tool.py
```

| Component              | Description                                                        |
| ---------------------- | ------------------------------------------------------------------ |
| `frontend.py`          | Streamlit application and user interaction layer                   |
| `main.py`              | Agent definitions, workflow configuration, and LangGraph execution |
| `tools/tavily_tool.py` | Tavily-powered web search integration                              |
| `tools/flight_tool.py` | Custom flight search functionality                                 |
| `requirements.txt`     | Python package dependencies                                        |
| `.env`                 | Local configuration and API credentials                            |

---

## 07. Installation and Execution

### Prerequisites

Ensure the following are available:

- Python 3.10+
- Git
- Groq API credentials
- Tavily API credentials
- PostgreSQL database

### Step 1 — Clone the repository

```bash
git clone <YOUR_REPOSITORY_URL>
cd MultiAgentSystem
```

### Step 2 — Create a virtual environment

```bash
python -m venv langgraph_env3
```

Activate on Windows:

```bash
langgraph_env3\Scripts\activate
```

### Step 3 — Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4 — Configure environment variables

Create a `.env` file in the root directory.

```env
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key
DATABASE_URL=your_postgresql_connection_string
```

Configure valid credentials before running the application.

### Step 5 — Launch the application

```bash
streamlit run frontend.py
```

The application will be available at:

```text
http://localhost:8501
```

---

## 08. Configuration and Security

Sensitive credentials are managed through environment variables rather than being embedded directly in application source code.

**Security considerations:**

- API credentials must not be committed to version control.
- `.env` should be excluded through `.gitignore`.
- Cloud deployment secrets should be configured through Streamlit Community Cloud.
- Database credentials should remain private.
- Production credentials should be rotated if exposed.

---

## 09. Deployment

VÉLUNARA is publicly deployed using Streamlit Community Cloud.

**Production Application:**

[https://multi-agent-ai-travel-planner.streamlit.app/](https://multi-agent-ai-travel-planner.streamlit.app/)

The deployed application connects to its configured external services using cloud-managed secrets and database credentials.

---

## 10. Engineering Scope and Future Improvements

Potential extensions to the current architecture include:

- Parallel execution of independent research agents.
- More comprehensive flight and hotel provider integrations.
- Budget-aware itinerary optimization.
- Interactive destination maps and visualization.
- Weather-aware travel recommendations.
- User authentication and personalized trip history.
- Automated testing and continuous integration.
- Agent-level observability, tracing, and performance monitoring.
- Improved error recovery and retry mechanisms.

---

## 11. Author

**Bhargavi Akula**

B.Tech — Computer Science and Engineering 

**Areas of Interest:** Artificial Intelligence | Agentic AI | Multi-Agent Systems | Software Engineering | Generative AI

---
