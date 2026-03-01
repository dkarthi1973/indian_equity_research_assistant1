# Standalone Setup Guide: Claude Key Configuration & Running Without Docker

**Author:** Manus AI

**Date:** February 28, 2026

**Version:** 1.0

---

## Table of Contents

1. [Getting Your Claude API Key](#1-getting-your-claude-api-key)
2. [Configuring the Claude Key](#2-configuring-the-claude-key)
3. [Running Backend Standalone](#3-running-backend-standalone)
4. [Running Frontend Standalone](#4-running-frontend-standalone)
5. [Complete Standalone Setup (Windows)](#5-complete-standalone-setup-windows)
6. [Complete Standalone Setup (Linux)](#6-complete-standalone-setup-linux)
7. [Verifying Everything Works](#7-verifying-everything-works)
8. [Troubleshooting](#8-troubleshooting)

---

## 1. Getting Your Claude API Key

### Step 1.1: Create an Anthropic Account

1. Go to [console.anthropic.com](https://console.anthropic.com)
2. Click **"Sign Up"** or **"Log In"** if you already have an account
3. Complete the registration process with your email

### Step 1.2: Access the API Keys Page

1. After logging in, click on your **profile icon** in the top-right corner
2. Select **"API Keys"** from the dropdown menu
3. You'll see your existing API keys (if any)

### Step 1.3: Create a New API Key

1. Click the **"Create Key"** button
2. Give it a name like `"Indian Equity Research Assistant"`
3. Click **"Create"**
4. **Important**: Copy the key immediately and save it somewhere safe. You won't be able to see it again.

Your API key will look something like this:
```
sk-ant-v0-1234567890abcdefghijklmnopqrstuvwxyz1234567890abcdefghijklmnopqrstuvwxyz
```

---

## 2. Configuring the Claude Key

### Method 1: Using the .env File (Recommended)

This is the easiest and most secure method.

#### On Windows:

1. Navigate to your project directory:
   ```cmd
   cd C:\path\to\indian-equity-research-assistant
   ```

2. Open the `.env` file with Notepad:
   ```cmd
   notepad .env
   ```

3. Find the line that says:
   ```
   ANTHROPIC_API_KEY="your_claude_pro_api_key"
   ```

4. Replace it with your actual API key:
   ```
   ANTHROPIC_API_KEY="sk-ant-v0-1234567890abcdefghijklmnopqrstuvwxyz1234567890abcdefghijklmnopqrstuvwxyz"
   ```

5. **Important**: Do NOT include extra quotes. It should look exactly like:
   ```
   ANTHROPIC_API_KEY=sk-ant-v0-1234567890abcdefghijklmnopqrstuvwxyz1234567890abcdefghijklmnopqrstuvwxyz
   ```

6. Save the file (Ctrl+S) and close Notepad

#### On Linux:

1. Navigate to your project directory:
   ```bash
   cd /path/to/indian-equity-research-assistant
   ```

2. Open the `.env` file with nano:
   ```bash
   nano .env
   ```

3. Find the line:
   ```
   ANTHROPIC_API_KEY="your_claude_pro_api_key"
   ```

4. Replace it with your API key:
   ```
   ANTHROPIC_API_KEY=sk-ant-v0-1234567890abcdefghijklmnopqrstuvwxyz1234567890abcdefghijklmnopqrstuvwxyz
   ```

5. Save and exit (Ctrl+X, then Y, then Enter)

### Method 2: Using Environment Variables (Advanced)

If you prefer not to use a `.env` file, you can set the API key as a system environment variable.

#### On Windows (Command Prompt):

```cmd
setx ANTHROPIC_API_KEY "sk-ant-v0-1234567890abcdefghijklmnopqrstuvwxyz1234567890abcdefghijklmnopqrstuvwxyz"
```

Then restart Command Prompt for the change to take effect.

#### On Windows (PowerShell):

```powershell
[Environment]::SetEnvironmentVariable("ANTHROPIC_API_KEY", "sk-ant-v0-1234567890abcdefghijklmnopqrstuvwxyz1234567890abcdefghijklmnopqrstuvwxyz", "User")
```

#### On Linux (Bash):

Add this line to your `.bashrc` or `.bash_profile`:

```bash
export ANTHROPIC_API_KEY="sk-ant-v0-1234567890abcdefghijklmnopqrstuvwxyz1234567890abcdefghijklmnopqrstuvwxyz"
```

Then reload your shell:

```bash
source ~/.bashrc
```

### Method 3: Hardcoding (Not Recommended for Production)

You can also hardcode the API key directly in the Python files, but this is **not recommended** for security reasons.

If you must do this, edit `src/core/config.py`:

```python
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    ANTHROPIC_API_KEY: str = "sk-ant-v0-1234567890abcdefghijklmnopqrstuvwxyz1234567890abcdefghijklmnopqrstuvwxyz"
    # ... rest of the settings
```

---

## 3. Running Backend Standalone

The backend is a FastAPI application that runs on port 8000.

### Step 3.1: Set Up Virtual Environment

#### On Windows:

```cmd
python -m venv venv
.\venv\Scripts\activate
```

#### On Linux:

```bash
python3.11 -m venv venv
source venv/bin/activate
```

### Step 3.2: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 3.3: Initialize Database

```bash
python -m src.database.init_db
```

You should see:
```
Creating database tables...
Database tables created.
```

### Step 3.4: Run the Backend

```bash
uvicorn src.api.main:app --reload
```

**Expected Output:**
```
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Started server process [12345]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

### Step 3.5: Verify Backend is Running

Open your browser and go to:
```
http://127.0.0.1:8000/docs
```

You should see the **FastAPI Interactive API Documentation** page. This confirms the backend is running correctly.

---

## 4. Running Frontend Standalone

The frontend is a Streamlit application that runs on port 8501.

### Step 4.1: Open a New Terminal/Command Prompt

**Important**: Keep the backend running in the first terminal. Open a **second** terminal window.

### Step 4.2: Activate Virtual Environment

#### On Windows (in the new terminal):

```cmd
cd C:\path\to\indian-equity-research-assistant
.\venv\Scripts\activate
```

#### On Linux (in the new terminal):

```bash
cd /path/to/indian-equity-research-assistant
source venv/bin/activate
```

### Step 4.3: Run the Frontend

```bash
streamlit run src/streamlit_app.py
```

**Expected Output:**
```
  You can now view your Streamlit app in your browser.

  Local URL: http://localhost:8501
  Network URL: http://192.168.x.x:8501
```

Streamlit will automatically open your browser to the application.

### Step 4.4: Verify Frontend is Running

The Streamlit app should automatically open in your browser at:
```
http://localhost:8501
```

If it doesn't open automatically, manually navigate to that URL.

---

## 5. Complete Standalone Setup (Windows)

### Quick Reference: All Steps in Order

1. **Extract the project ZIP file**

2. **Open Command Prompt** and navigate to the project:
   ```cmd
   cd C:\path\to\indian-equity-research-assistant
   ```

3. **Configure Claude Key**:
   ```cmd
   notepad .env
   ```
   Replace `ANTHROPIC_API_KEY="your_claude_pro_api_key"` with your actual key

4. **Create Virtual Environment**:
   ```cmd
   python -m venv venv
   .\venv\Scripts\activate
   ```

5. **Install Dependencies**:
   ```cmd
   pip install -r requirements.txt
   ```

6. **Initialize Database**:
   ```cmd
   python -m src.database.init_db
   ```

7. **Terminal 1 - Start Backend**:
   ```cmd
   uvicorn src.api.main:app --reload
   ```
   Leave this terminal open and running.

8. **Terminal 2 - Start Frontend**:
   - Open a **new Command Prompt window**
   - Navigate to the project directory:
     ```cmd
     cd C:\path\to\indian-equity-research-assistant
     ```
   - Activate virtual environment:
     ```cmd
     .\venv\Scripts\activate
     ```
   - Run Streamlit:
     ```cmd
     streamlit run src/streamlit_app.py
     ```

9. **Access the Application**:
   - Frontend: http://localhost:8501
   - Backend API Docs: http://127.0.0.1:8000/docs

### Using Batch Scripts (Easier)

Create `start_backend.bat` in the project root:

```batch
@echo off
cd /d "%~dp0"
call venv\Scripts\activate.bat
uvicorn src.api.main:app --reload
pause
```

Create `start_frontend.bat` in the project root:

```batch
@echo off
cd /d "%~dp0"
call venv\Scripts\activate.bat
streamlit run src/streamlit_app.py
pause
```

Then simply:
1. Double-click `start_backend.bat`
2. Double-click `start_frontend.bat`

---

## 6. Complete Standalone Setup (Linux)

### Quick Reference: All Steps in Order

1. **Extract the project ZIP file**

2. **Open Terminal** and navigate to the project:
   ```bash
   cd /path/to/indian-equity-research-assistant
   ```

3. **Configure Claude Key**:
   ```bash
   nano .env
   ```
   Replace `ANTHROPIC_API_KEY="your_claude_pro_api_key"` with your actual key

4. **Create Virtual Environment**:
   ```bash
   python3.11 -m venv venv
   source venv/bin/activate
   ```

5. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

6. **Initialize Database**:
   ```bash
   python -m src.database.init_db
   ```

7. **Terminal 1 - Start Backend**:
   ```bash
   uvicorn src.api.main:app --reload
   ```
   Leave this terminal open and running.

8. **Terminal 2 - Start Frontend**:
   - Open a **new terminal window**
   - Navigate to the project directory:
     ```bash
     cd /path/to/indian-equity-research-assistant
     ```
   - Activate virtual environment:
     ```bash
     source venv/bin/activate
     ```
   - Run Streamlit:
     ```bash
     streamlit run src/streamlit_app.py
     ```

9. **Access the Application**:
   - Frontend: http://localhost:8501
   - Backend API Docs: http://127.0.0.1:8000/docs

### Using Shell Scripts (Easier)

Create `start_backend.sh`:

```bash
#!/bin/bash
cd "$(dirname "$0")"
source venv/bin/activate
uvicorn src.api.main:app --reload
```

Create `start_frontend.sh`:

```bash
#!/bin/bash
cd "$(dirname "$0")"
source venv/bin/activate
streamlit run src/streamlit_app.py
```

Make them executable:

```bash
chmod +x start_backend.sh
chmod +x start_frontend.sh
```

Then run:

```bash
./start_backend.sh  # In terminal 1
./start_frontend.sh # In terminal 2
```

---

## 7. Verifying Everything Works

### Checklist

- [ ] Backend is running (you see "Uvicorn running on http://127.0.0.1:8000")
- [ ] Frontend is running (you see "Local URL: http://localhost:8501")
- [ ] You can access http://127.0.0.1:8000/docs (API documentation)
- [ ] You can access http://localhost:8501 (Streamlit app)
- [ ] The Streamlit app shows a login screen
- [ ] You can create a new account
- [ ] You can log in with your new account
- [ ] You can see the Dashboard
- [ ] You can access the Chat/Analysis tab
- [ ] You can send a message to the AI assistant

### Test Request

In the Chat/Analysis tab, try this request:

```
Generate a brief equity research report on Reliance Industries
```

You should get a response from the Claude AI assistant.

---

## 8. Troubleshooting

### Issue: "ANTHROPIC_API_KEY not found"

**Solution**: 
1. Check that you've properly configured the `.env` file
2. Ensure the backend has been restarted after updating `.env`
3. Verify the API key format (should start with `sk-ant-`)

### Issue: "ModuleNotFoundError: No module named 'fastapi'"

**Solution**:
1. Ensure your virtual environment is activated (you should see `(venv)` in your prompt)
2. Run `pip install -r requirements.txt` again

### Issue: "Address already in use" on port 8000

**Solution**:
1. Another application is using port 8000
2. Run backend on a different port: `uvicorn src.api.main:app --reload --port 8002`
3. Update the frontend to use the new port in `src/ui/login.py` (change `API_URL`)

### Issue: "Address already in use" on port 8501

**Solution**:
1. Another application is using port 8501
2. Run frontend on a different port: `streamlit run src/streamlit_app.py --server.port 8502`

### Issue: Streamlit shows "Please wait..." indefinitely

**Solution**:
1. Ensure the backend is running
2. Check that the API URL in the frontend is correct
3. Open browser developer console (F12) and check for network errors
4. Verify the Claude API key is correctly configured

### Issue: "Connection refused" when accessing the app

**Solution**:
1. Make sure both backend and frontend are running
2. Check that you're using the correct URLs:
   - Frontend: `http://localhost:8501`
   - Backend: `http://127.0.0.1:8000`
3. Ensure no firewall is blocking the ports

### Issue: Database error "No such table: user"

**Solution**:
1. Run the database initialization: `python -m src.database.init_db`
2. This will create all necessary tables

---

## Quick Command Reference

| Task | Windows | Linux |
| :--- | :--- | :--- |
| Create venv | `python -m venv venv` | `python3.11 -m venv venv` |
| Activate venv | `.\venv\Scripts\activate` | `source venv/bin/activate` |
| Install deps | `pip install -r requirements.txt` | `pip install -r requirements.txt` |
| Init database | `python -m src.database.init_db` | `python -m src.database.init_db` |
| Run backend | `uvicorn src.api.main:app --reload` | `uvicorn src.api.main:app --reload` |
| Run frontend | `streamlit run src/streamlit_app.py` | `streamlit run src/streamlit_app.py` |
| Edit .env | `notepad .env` | `nano .env` |
| Deactivate venv | `deactivate` | `deactivate` |

---

## File Locations Reference

| File | Purpose | Location |
| :--- | :--- | :--- |
| `.env` | Configuration file with API keys | `./` (project root) |
| `requirements.txt` | Python dependencies | `./` (project root) |
| `src/api/main.py` | FastAPI backend entry point | `./src/api/` |
| `src/streamlit_app.py` | Streamlit frontend entry point | `./src/` |
| `data/equity_research.db` | SQLite database | `./data/` |
| `src/core/config.py` | Configuration settings | `./src/core/` |

---

## Security Notes

1. **Never commit `.env` to version control** - It contains your API key
2. **Keep your API key secret** - Don't share it with anyone
3. **Rotate your API key regularly** - Generate new keys in the Anthropic console
4. **Use environment variables in production** - Don't hardcode keys in source code
5. **Monitor your API usage** - Check the Anthropic console for unexpected charges

---

## Next Steps

After successfully running the application:

1. **Explore the Dashboard** - See market summary and watchlist
2. **Try the Chat Interface** - Ask the AI assistant questions about stocks
3. **Generate Reports** - Create detailed equity research reports
4. **Customize** - Modify the code to add your own features
5. **Deploy** - Follow the deployment guides for production setup

---

**Document Version:** 1.0

**Last Updated:** February 28, 2026

**Author:** Manus AI

For more information, refer to the other deployment guides in the project.
