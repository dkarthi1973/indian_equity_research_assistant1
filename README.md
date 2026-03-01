# AI-Powered Indian Equity Research Assistant

This project is a complete, production-ready implementation of an AI-Powered Indian Equity Research Assistant, as detailed in the technical specification.

## Features

- **Conversational Interface**: Interact with the assistant using natural language to perform complex financial analysis.
- **Multi-Agent System**: A team of specialized AI agents for data retrieval, financial modeling, and report generation, orchestrated by LangGraph.
- **Real-time Data**: Integrated with financial data providers for the Indian market through an MCP server (placeholder).
- **Secure Authentication**: JWT-based authentication for secure access to the platform.
- **Intuitive UI**: A Streamlit-based web application with a dashboard, chat interface, and report viewer.

## Technology Stack

- **Python**: 3.11
- **FastAPI**: 0.115.6
- **Streamlit**: 1.30.0
- **LangGraph**: 0.4.7
- **SQLAlchemy**: 2.0
- **SQLite**: 3
- **Claude Pro**: (via API)

## Project Structure

```
.
├── data/
│   └── equity_research.db
├── docs/
├── src/
│   ├── agents/
│   ├── api/
│   ├── core/
│   ├── database/
│   ├── schemas/
│   ├── ui/
│   └── utils/
├── tests/
├── .env
├── .env.example
├── docker-compose.yml
├── Dockerfile.backend
├── Dockerfile.frontend
├── pyproject.toml
└── README.md
```

## Getting Started

### Prerequisites

- Docker and Docker Compose
- Python 3.11
- An Anthropic API key for Claude Pro

### Installation

1. **Clone the repository:**
   ```bash
   git clone <repository_url>
   cd indian-equity-research-assistant
   ```

2. **Set up environment variables:**
   - Copy the `.env.example` file to `.env`.
   - Open the `.env` file and add your Anthropic API key.

3. **Build and run the services using Docker Compose:**
   ```bash
   docker-compose up --build
   ```

### Usage

1. **Access the Streamlit frontend:**
   - Open your web browser and navigate to `http://localhost:8501`.

2. **Create an account and log in:**
   - Use the signup form to create a new user account.
   - Log in with your new credentials.

3. **Interact with the assistant:**
   - Use the chat interface to make requests, such as:
     > "Generate a detailed equity research report on Reliance Industries, focusing on their Q4 earnings, and compare their key financial ratios against TCS and Infosys."

4. **View reports:**
   - Navigate to the dashboard to see a list of your recently generated reports.
   - Click on a report to view its content in the report viewer.

## Development

### Running without Docker

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Initialize the database:**
   ```bash
   python -m src.database.init_db
   ```

3. **Run the FastAPI backend:**
   ```bash
   uvicorn src.api.main:app --reload
   ```

4. **Run the Streamlit frontend in a separate terminal:**
   ```bash
   streamlit run src/streamlit_app.py
   ```

### Running Tests

To run the test suite:

```bash
pytest
```
