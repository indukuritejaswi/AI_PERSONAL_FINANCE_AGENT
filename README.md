# AI Personal Finance Agent

An AI-powered personal finance assistant that helps users manage their income, expenses, budgets and savings through an interactive interface and natural-language conversations.

## Features

- **Income Management:** Add, view, update and delete income records.
- **Expense Management:** Track and manage daily expenses.
- **Budget Management:** Create and monitor budgets.
- **Savings Management:** Set savings goals and track progress.
- **AI Finance Assistant:** Ask questions about personal financial information using natural language.
- **RAG Integration:** Upload PDF documents and ask questions based on their content.
- **MCP Integration:** Connect financial tools to the AI assistant through the Model Context Protocol.
- **LangGraph:** Manage the AI agent workflow and tool execution.
- **Guardrails AI:** Apply input and output validation.
- **LangSmith:** Trace and monitor AI execution.
- **Prometheus and Grafana:** Monitor backend API performance.
- **Docker:** Containerize the frontend and backend services.

## Technology Stack

- **Frontend:** Streamlit
- **Backend:** FastAPI
- **Database:** Supabase
- **Large Language Model:** Groq
- **Agent Orchestration:** LangGraph
- **Tool Integration:** Model Context Protocol (MCP)
- **Document Processing:** PyMuPDF
- **Text Embeddings:** Sentence Transformers
- **Vector Search:** FAISS
- **AI Validation:** Guardrails AI
- **LLM Observability:** LangSmith
- **API Monitoring:** Prometheus and Grafana
- **Containerization:** Docker and Docker Compose

## Project Structure

```text
AI_PERSONAL_FINANCE_AGENT/
│
├── backend/
│   ├── main.py
│   ├── database.py
│   ├── ai_assistant.py
│   ├── rag.py
│   ├── mcp_server.py
│   ├── mcp_client.py
│   ├── Dockerfile
│   └── requirements.txt
│
├── frontend/
│   ├── app.py
│   ├── Dockerfile
│   └── requirements.txt
│
├── pages/
│   ├── dashboard.py
│   ├── income.py
│   ├── expenses.py
│   ├── budget.py
│   ├── savings.py
│   └── ai_assistant.py
│
├── docker-compose.yml
├── prometheus.yml
├── .dockerignore
├── .gitignore
├── requirements.txt
└── README.md
```

## Environment Variables

Create a `.env` file in the project root and configure:

```env
SUPABASE_URL=your_supabase_url
SUPABASE_PUBLISHABLE_KEY=your_supabase_key
GROQ_API_KEY=your_groq_api_key

LANGSMITH_TRACING=true
LANGSMITH_API_KEY=your_langsmith_api_key
LANGSMITH_PROJECT=AI_Personal_Finance_Agent
LANGSMITH_ENDPOINT=https://aws.api.smith.langchain.com
```

Never upload your `.env` file or expose API keys publicly.

## Running the Project Locally

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd AI_PERSONAL_FINANCE_AGENT
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv
```

Windows:

```powershell
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Start the backend

```bash
uvicorn backend.main:app --reload
```

Backend API documentation:

`http://localhost:8000/docs`

### 5. Start the frontend

Open another terminal:

```bash
streamlit run frontend/app.py
```

Frontend:

`http://localhost:8501`

## Running with Docker

Make sure Docker Desktop is running.

```bash
docker compose up --build
```

Frontend: `http://localhost:8501`

Backend: `http://localhost:8000/docs`

## Deployment

- Backend: Render
- Frontend: Streamlit Community Cloud
- Database: Supabase

## Project Objective

The objective of this project is to combine personal finance management with AI capabilities, enabling users to interact with their financial data, understand their spending patterns and retrieve information from uploaded financial documents through natural-language queries.

---

**Note:** This project is a learning and development prototype. Use test data during evaluation and secure authentication and sensitive financial information before production use.