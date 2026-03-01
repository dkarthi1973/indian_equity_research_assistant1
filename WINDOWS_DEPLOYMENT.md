# Windows Deployment Guide: Indian Equity Research Assistant

**Author:** Manus AI

**Date:** February 28, 2026

**Version:** 1.0

---

## 1. Introduction

This guide provides Windows-specific instructions for deploying the Indian Equity Research Assistant. It includes batch scripts and step-by-step procedures optimized for Windows environments.

## 2. System Requirements for Windows

| Component | Requirement |
| :--- | :--- |
| **Operating System** | Windows 10 (Build 1909+) or Windows Server 2019+ |
| **Processor** | 2+ cores (4+ recommended) |
| **RAM** | 4 GB minimum (8 GB recommended) |
| **Storage** | 10 GB free space (SSD recommended) |
| **Python** | 3.11.x |

## 3. Step-by-Step Installation

### 3.1. Install Python 3.11

1.  Download Python 3.11 from [python.org](https://www.python.org/downloads/windows/).
2.  Run the installer.
3.  **Crucially**: Check the box "Add Python 3.11 to PATH".
4.  Complete the installation.
5.  Verify by opening Command Prompt and running:
    ```cmd
    python --version
    ```

### 3.2. Install Git for Windows

1.  Download Git from [git-scm.com](https://git-scm.com/download/win).
2.  Run the installer with default settings.
3.  Verify by opening Command Prompt and running:
    ```cmd
    git --version
    ```

### 3.3. Clone the Project

Open Command Prompt and run:

```cmd
git clone <repository_url>
cd indian-equity-research-assistant
```

### 3.4. Create and Activate Virtual Environment

```cmd
python -m venv venv
.\venv\Scripts\activate
```

After activation, you should see `(venv)` at the beginning of your command prompt line.

### 3.5. Install Dependencies

```cmd
pip install -r requirements.txt
```

This may take several minutes.

### 3.6. Configure Environment Variables

1.  Open the `.env` file in Notepad:
    ```cmd
    notepad .env
    ```

2.  Update the following values:
    ```
    ANTHROPIC_API_KEY="your_claude_pro_api_key"
    DATABASE_URL="sqlite:///./data/equity_research.db"
    SECRET_KEY="your_random_secret_key_here"
    ALGORITHM="HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES=30
    ```

3.  Save and close the file.

### 3.7. Initialize the Database

```cmd
python -m src.database.init_db
```

You should see: `Creating database tables... Database tables created.`

## 4. Running the Application

### 4.1. Create Batch Scripts for Easy Startup

Create a file named `start_backend.bat` in the project root:

```batch
@echo off
echo Starting FastAPI Backend...
.\venv\Scripts\activate
uvicorn src.api.main:app --reload
pause
```

Create a file named `start_frontend.bat` in the project root:

```batch
@echo off
echo Starting Streamlit Frontend...
.\venv\Scripts\activate
streamlit run src/streamlit_app.py
pause
```

### 4.2. Start the Application

1.  **Double-click `start_backend.bat`** to start the FastAPI backend. A new Command Prompt window will open.
2.  **Double-click `start_frontend.bat`** to start the Streamlit frontend. Another Command Prompt window will open, and your browser will automatically navigate to the application.

### 4.3. Access the Application

-   **Streamlit UI**: http://localhost:8501
-   **API Documentation**: http://localhost:8000/docs

## 5. Production Deployment on Windows

### 5.1. Install Waitress

Waitress is a production-grade WSGI/ASGI server for Windows.

```cmd
.\venv\Scripts\activate
pip install waitress
```

### 5.2. Create a Backend Runner Script

Create a file named `run_backend.py` in the project root:

```python
from waitress import serve
from src.api.main import app

if __name__ == "__main__":
    serve(app, host="0.0.0.0", port=8000, threads=4)
```

### 5.3. Create Production Batch Scripts

Create `start_backend_production.bat`:

```batch
@echo off
.\venv\Scripts\activate
python run_backend.py
pause
```

Create `start_frontend_production.bat`:

```batch
@echo off
.\venv\Scripts\activate
streamlit run src/streamlit_app.py --server.port 8501 --server.headless true
pause
```

### 5.4. Install as Windows Services (Using NSSM)

1.  **Download NSSM** from [nssm.cc](https://nssm.cc/download).
2.  Extract `nssm.exe` to a location in your PATH (e.g., `C:\Windows\System32`).
3.  **Install the FastAPI backend service:**
    ```cmd
    nssm install FastAPIApp "C:\path\to\your\project\venv\Scripts\python.exe" "C:\path\to\your\project\run_backend.py"
    ```
4.  **Install the Streamlit frontend service:**
    ```cmd
    nssm install StreamlitApp "C:\path\to\your\project\venv\Scripts\streamlit.exe" "run src/streamlit_app.py"
    ```
5.  **Start the services:**
    - Open `services.msc` (Services application).
    - Find `FastAPIApp` and `StreamlitApp`.
    - Right-click and select "Start".
    - (Optional) Set them to "Automatic" startup type.

### 5.5. Configure IIS as a Reverse Proxy (Optional)

If you prefer to use IIS instead of Nginx:

1.  **Install IIS** on your Windows Server.
2.  **Install Application Request Routing (ARR)** and URL Rewrite modules.
3.  **Create a new website** in IIS pointing to your application.
4.  **Configure URL Rewrite rules** to proxy requests to your backend and frontend.

## 6. Backup and Maintenance

### 6.1. Automated Database Backups

Create a batch script named `backup_database.bat`:

```batch
@echo off
setlocal enabledelayedexpansion

REM Set the backup directory
set BACKUP_DIR=C:\backups\equity_research

REM Create the backup directory if it doesn't exist
if not exist "%BACKUP_DIR%" mkdir "%BACKUP_DIR%"

REM Get current date and time
for /f "tokens=2-4 delims=/ " %%a in ('date /t') do (set mydate=%%c-%%a-%%b)
for /f "tokens=1-2 delims=/:" %%a in ('time /t') do (set mytime=%%a-%%b)

REM Copy the database file
copy "data\equity_research.db" "%BACKUP_DIR%\equity_research_%mydate%_%mytime%.db"

echo Backup completed: %BACKUP_DIR%\equity_research_%mydate%_%mytime%.db
pause
```

Run this script manually or schedule it using Windows Task Scheduler.

### 6.2. Schedule Backups with Task Scheduler

1.  Open **Task Scheduler**.
2.  Click **Create Basic Task**.
3.  Name it "Equity Research Backup".
4.  Set the trigger to run daily at a specific time.
5.  Set the action to run `backup_database.bat`.

## 7. Troubleshooting

### Issue: "Python is not recognized"

**Solution**: Python is not in your PATH. Reinstall Python and ensure you check "Add Python to PATH".

### Issue: "ModuleNotFoundError: No module named 'fastapi'"

**Solution**: Ensure your virtual environment is activated (you should see `(venv)` in your command prompt).

### Issue: "Address already in use" on port 8000 or 8501

**Solution**: Another application is using the port. Either close that application or run on a different port:
```cmd
uvicorn src.api.main:app --reload --port 8002
```

### Issue: Streamlit shows "Please wait..." indefinitely

**Solution**: 
1.  Ensure the FastAPI backend is running.
2.  Check the browser's developer console (F12) for network errors.
3.  Verify the API URL in `src/ui/login.py` is correct.

## 8. Updating the Application

1.  Stop the running services.
2.  Open Command Prompt in the project directory.
3.  Pull the latest code:
    ```cmd
    git pull
    ```
4.  Activate the virtual environment:
    ```cmd
    .\venv\Scripts\activate
    ```
5.  Install any new dependencies:
    ```cmd
    pip install -r requirements.txt
    ```
6.  Restart the services.

## 9. Performance Tips for Windows

-   **Use SSD storage** for faster database access.
-   **Allocate sufficient RAM** to avoid memory swapping.
-   **Monitor CPU and memory usage** using Task Manager.
-   **Increase Waitress threads** if handling high concurrent traffic:
    ```python
    serve(app, host="0.0.0.0", port=8000, threads=8)
    ```

## 10. Additional Resources

-   **Python on Windows**: [https://docs.python.org/3/using/windows.html](https://docs.python.org/3/using/windows.html)
-   **Waitress Documentation**: [https://docs.pylonsproject.org/projects/waitress/](https://docs.pylonsproject.org/projects/waitress/)
-   **NSSM**: [https://nssm.cc/](https://nssm.cc/)
-   **Windows Task Scheduler**: [https://docs.microsoft.com/en-us/windows/win32/taskschd/task-scheduler-start-page](https://docs.microsoft.com/en-us/windows/win32/taskschd/task-scheduler-start-page)

---

**Document Version:** 1.0

**Last Updated:** February 28, 2026

**Author:** Manus AI
