# Installation Guide: Indian Equity Research Assistant

This guide provides step-by-step instructions for installing and running the Indian Equity Research Assistant on your local machine, with a focus on Windows compatibility.

## System Requirements

- **Operating System**: Windows 10 or later
- **Python**: 3.11 or later
- **RAM**: Minimum 4GB (8GB recommended)
- **Disk Space**: Minimum 2GB for dependencies and database

## Prerequisites

### 1. Install Python 3.11

1. Download Python 3.11 from [python.org](https://www.python.org/downloads/).
2. Run the installer and ensure you check the box for **"Add Python to PATH"**.
3. Verify the installation by opening Command Prompt and running:
   ```cmd
   python --version
   ```

### 2. Install Git (Optional but Recommended)

Download and install Git from [git-scm.com](https://git-scm.com/download/win).

## Installation Steps

### Step 1: Download or Clone the Project

**Option A: Using Git**
```cmd
git clone <repository_url>
cd indian-equity-research-assistant
```

**Option B: Manual Download**
- Download the project as a ZIP file from the repository.
- Extract the ZIP file to a folder on your computer.
- Open Command Prompt and navigate to the project folder.

### Step 2: Create a Virtual Environment

Creating a virtual environment isolates the project dependencies from your system Python installation.

```cmd
python -m venv venv
```

Activate the virtual environment:

```cmd
venv\Scripts\activate
```

You should see `(venv)` at the beginning of your Command Prompt line, indicating the virtual environment is active.

### Step 3: Install Dependencies

With the virtual environment activated, install the required packages:

```cmd
pip install -r requirements.txt
```

This may take a few minutes as it downloads and installs all dependencies.

### Step 4: Configure Environment Variables

1. Open the `.env` file in the project root directory using a text editor (e.g., Notepad).
2. Replace `your_claude_pro_api_key` with your actual Anthropic API key:
   ```
   ANTHROPIC_API_KEY="sk-ant-xxxxxxxxxxxxx"
   DATABASE_URL="sqlite:///./data/equity_research.db"
   SECRET_KEY="a_very_secret_key_for_jwt"
   ALGORITHM="HS256"
   ACCESS_TOKEN_EXPIRE_MINUTES=30
   ```
3. Save the file.

### Step 5: Initialize the Database

Run the database initialization script to create the SQLite database and tables:

```cmd
python -m src.database.init_db
```

You should see the message: `Creating database tables... Database tables created.`

## Running the Application

The application consists of two components: the FastAPI backend and the Streamlit frontend. You need to run both in separate Command Prompt windows.

### Terminal 1: Run the FastAPI Backend

```cmd
uvicorn src.api.main:app --reload
```

You should see output indicating the server is running on `http://127.0.0.1:8000`. The API documentation will be available at `http://127.0.0.1:8000/docs`.

### Terminal 2: Run the Streamlit Frontend

Open a new Command Prompt window, navigate to the project directory, and activate the virtual environment again:

```cmd
venv\Scripts\activate
streamlit run src/streamlit_app.py
```

Streamlit will open automatically in your default web browser at `http://localhost:8501`. If it doesn't, you can manually navigate to that URL.

## First-Time Usage

1. **Create an Account**: On the login screen, scroll down and use the "Create a new account" form to sign up with a username and password.
2. **Log In**: Use your new credentials to log in.
3. **Explore the Dashboard**: You'll see a market summary, watchlist, and recent reports.
4. **Try the Chat Interface**: Navigate to the "Chat/Analysis" tab and try a request like:
   > "Generate a detailed equity research report on Reliance Industries."

## Troubleshooting

### Issue: "Python is not recognized as an internal or external command"

**Solution**: Python is not in your PATH. Reinstall Python and ensure you check the "Add Python to PATH" option during installation.

### Issue: "ModuleNotFoundError: No module named 'fastapi'"

**Solution**: Ensure your virtual environment is activated (you should see `(venv)` in your Command Prompt) and run `pip install -r requirements.txt` again.

### Issue: "Address already in use" when running the backend

**Solution**: Another application is using port 8000. Either close the other application or run the backend on a different port:
```cmd
uvicorn src.api.main:app --reload --port 8001
```
Then update the API URL in the Streamlit app accordingly.

### Issue: "Could not connect to the API"

**Solution**: Ensure the FastAPI backend is running in another Command Prompt window. Check that both the backend and frontend are running on the correct ports (8000 and 8501, respectively).

## Stopping the Application

To stop the application:

1. In each Command Prompt window running the backend or frontend, press `Ctrl + C`.
2. Deactivate the virtual environment by typing `deactivate`.

## Next Steps

- Refer to the main [README.md](README.md) for more information about the project.
- Check the [Technical Specification](../technical_specification.md) for detailed architecture information.
- Explore the API documentation at `http://127.0.0.1:8000/docs` while the backend is running.

## Support

For issues or questions, please refer to the project documentation or contact the development team.
