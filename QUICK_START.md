# Quick Start Guide: Indian Equity Research Assistant

Get up and running with the Indian Equity Research Assistant in just 5 minutes!

## Prerequisites

- Python 3.11 installed on your system
- An Anthropic API key (Claude Pro account)
- 2GB of free disk space

## 5-Minute Setup

### Step 1: Extract and Navigate (1 minute)

```cmd
# Extract the ZIP file
# Navigate to the project directory in Command Prompt
cd indian-equity-research-assistant
```

### Step 2: Create Virtual Environment (1 minute)

```cmd
python -m venv venv
venv\Scripts\activate
```

### Step 3: Install Dependencies (2 minutes)

```cmd
pip install -r requirements.txt
```

### Step 4: Configure API Key (30 seconds)

Edit the `.env` file and replace:
```
ANTHROPIC_API_KEY="your_claude_pro_api_key"
```

### Step 5: Start the Application (30 seconds)

**Terminal 1 - Backend:**
```cmd
python -m src.database.init_db
uvicorn src.api.main:app --reload
```

**Terminal 2 - Frontend:**
```cmd
venv\Scripts\activate
streamlit run src/streamlit_app.py
```

## First Steps

1. **Create Account**: Sign up on the login screen
2. **Log In**: Use your credentials
3. **Try a Request**: In the Chat tab, type:
   ```
   Generate a detailed equity research report on Reliance Industries
   ```

## Common Commands

| Task | Command |
| :--- | :--- |
| Activate virtual environment | `venv\Scripts\activate` |
| Deactivate virtual environment | `deactivate` |
| Install dependencies | `pip install -r requirements.txt` |
| Initialize database | `python -m src.database.init_db` |
| Run backend | `uvicorn src.api.main:app --reload` |
| Run frontend | `streamlit run src/streamlit_app.py` |

## Access Points

- **Streamlit UI**: http://localhost:8501
- **API Documentation**: http://localhost:8000/docs
- **API Base URL**: http://localhost:8000/api/v1

## Troubleshooting

**Port already in use?**
```cmd
uvicorn src.api.main:app --reload --port 8001
```

**Module not found?**
Ensure virtual environment is activated: `venv\Scripts\activate`

**Need more help?**
See `INSTALLATION_GUIDE.md` for detailed instructions.

## Next Steps

1. Explore the API documentation at http://localhost:8000/docs
2. Read the `README.md` for comprehensive documentation
3. Check `PROJECT_SUMMARY.md` for architecture details
4. Review `INSTALLATION_GUIDE.md` for troubleshooting

---

**Happy analyzing!** 🚀
