# Native Deployment Guide: Indian Equity Research Assistant

**Author:** Manus AI

**Date:** February 28, 2026

**Version:** 1.0

---

## 1. Introduction

This guide provides comprehensive instructions for deploying the **AI-Powered Indian Equity Research Assistant** on your own infrastructure without using Docker or Docker Compose. It covers the entire process from environment setup to production deployment and maintenance for both **Windows** and **Linux** operating systems.

This native deployment approach offers maximum control over the environment but requires careful management of dependencies and system configurations.

## 2. System Requirements

Ensure your server or local machine meets the following minimum requirements before proceeding.

| Component | Minimum Requirement | Recommended | Notes |
| :--- | :--- | :--- | :--- |
| **Operating System** | Windows Server 2019 / Windows 10 | Windows Server 2022 | For Windows deployment |
| | Ubuntu 20.04 LTS / Debian 11 | Ubuntu 22.04 LTS | For Linux deployment |
| **Processor (CPU)** | 2 Cores | 4+ Cores | More cores improve concurrent request handling. |
| **Memory (RAM)** | 4 GB | 8 GB or more | Required for running the ML models and backend services. |
| **Storage** | 10 GB free space | 20 GB+ SSD | SSD is recommended for faster database and application performance. |
| **Python Version** | 3.11.x | 3.11.3 or later | The application is built and tested on Python 3.11. |

## 3. Prerequisites & Environment Setup

This section details the initial setup required on a clean system.

### 3.1. Install Python 3.11

**On Windows:**
1.  Download the Python 3.11 installer from the [official Python website](https://www.python.org/downloads/windows/).
2.  Run the installer. **Crucially, check the box that says "Add Python 3.11 to PATH"** during the installation process.
3.  Verify the installation by opening Command Prompt and running:
    ```cmd
    python --version
    pip --version
    ```

**On Linux (Ubuntu/Debian):**
1.  Update your package manager and install prerequisites:
    ```bash
    sudo apt update
    sudo apt install -y software-properties-common
    ```
2.  Add the `deadsnakes` PPA which contains recent Python versions:
    ```bash
    sudo add-apt-repository ppa:deadsnakes/ppa
    sudo apt update
    ```
3.  Install Python 3.11 and its development tools:
    ```bash
    sudo apt install -y python3.11 python3.11-venv python3.11-dev build-essential
    ```
4.  Verify the installation:
    ```bash
    python3.11 --version
    ```

### 3.2. Install Git

Git is required to clone the project repository.

**On Windows:**
- Download and install Git for Windows from [git-scm.com](https://git-scm.com/download/win).

**On Linux:**
```bash
sudo apt install -y git
```

### 3.3. Clone the Project Repository

Navigate to the directory where you want to store the project and clone the repository.

```bash
git clone <your_repository_url>
cd indian-equity-research-assistant
```

### 3.4. Set Up a Virtual Environment

A virtual environment is essential for isolating project dependencies.

**On Windows:**
```cmd
python -m venv venv
.\venv\Scripts\activate
```

**On Linux:**
```bash
python3.11 -m venv venv
source venv/bin/activate
```

After activation, your command prompt should be prefixed with `(venv)`.

### 3.5. Install Dependencies

With the virtual environment activated, install all the required Python packages.

```bash
pip install -r requirements.txt
```

### 3.6. Configure Environment Variables

1.  Create a `.env` file by copying the example file.

    **On Windows:**
    ```cmd
    copy .env.example .env
    ```

    **On Linux:**
    ```bash
    cp .env.example .env
    ```

2.  Open the `.env` file with a text editor (e.g., `notepad` on Windows, `nano` on Linux).
3.  Update the following variables:
    - `ANTHROPIC_API_KEY`: Your Claude Pro API key.
    - `SECRET_KEY`: **Change this to a long, random string.** You can generate one using an online tool or Python's `secrets` module.

### 3.7. Initialize the Database

Run the database initialization script to create the SQLite database file and its tables.

```bash
python -m src.database.init_db
```

After this step, you should see a new file at `data/equity_research.db`.

## 4. Local Development Setup

For development purposes, you will run the FastAPI backend and the Streamlit frontend as separate processes. This allows for features like hot-reloading, which automatically applies code changes.

### 4.1. Running the FastAPI Backend

Open a terminal, activate your virtual environment, and run the backend using `uvicorn`.

```bash
# Ensure your virtual environment is active
# (venv) ... >

uvicorn src.api.main:app --reload
```

- The `--reload` flag enables hot-reloading, which is ideal for development.
- The backend will be accessible at `http://127.0.0.1:8000`.
- You can view the interactive API documentation at `http://127.0.0.1:8000/docs`.

### 4.2. Running the Streamlit Frontend

Open a **second, separate terminal**, navigate to the project directory, and activate the virtual environment again.

**On Windows:**
```cmd
.\venv\Scripts\activate
streamlit run src/streamlit_app.py
```

**On Linux:**
```bash
source venv/bin/activate
streamlit run src/streamlit_app.py
```

- Streamlit will start the web application, typically on port 8501.
- It will provide a URL (e.g., `http://localhost:8501`) that you can open in your web browser.

### 4.3. First-Time Use

1.  Navigate to the Streamlit URL in your browser.
2.  Use the signup form to create a new user account.
3.  Log in with your newly created credentials.
4.  You can now interact with the application through the dashboard and chat interface.

## 5. Production Deployment

Deploying the application in a production environment requires a more robust setup than the local development server. This involves using a production-grade web server, running the applications as services, and setting up a reverse proxy for security and scalability.

### 5.1. Production Web Server for FastAPI

The `uvicorn` development server is not suitable for production. Instead, you should use a production-ready ASGI server like **Gunicorn** (on Linux) or **Waitress** (on Windows).

#### 5.1.1. On Linux (with Gunicorn)

Gunicorn is a mature, widely-used WSGI/ASGI server for Unix-like systems.

1.  **Install Gunicorn:**
    ```bash
    # Ensure your virtual environment is active
    pip install gunicorn
    ```

2.  **Run FastAPI with Gunicorn:**
    From your project directory, run the following command:
    ```bash
    gunicorn -w 4 -k uvicorn.workers.UvicornWorker src.api.main:app
    ```
    - `-w 4`: Specifies the number of worker processes. A good starting point is `(2 * number_of_cpu_cores) + 1`.
    - `-k uvicorn.workers.UvicornWorker`: Tells Gunicorn to use Uvicorn's high-performance worker class.
    - This will start the backend on port 8000 by default.

#### 5.1.2. On Windows (with Waitress)

Waitress is a production-quality WSGI server that runs on Windows.

1.  **Install Waitress:**
    ```cmd
    # Ensure your virtual environment is active
    pip install waitress
    ```

2.  **Create a runner script:**
    Create a file named `run_backend.py` in the project's root directory with the following content:
    ```python
    from waitress import serve
    from src.api.main import app

    serve(app, host="0.0.0.0", port=8000)
    ```

3.  **Run FastAPI with Waitress:**
    ```cmd
    python run_backend.py
    ```

### 5.2. Reverse Proxy Setup (Nginx)

A reverse proxy like Nginx sits in front of your applications and offers several benefits:
- **Load Balancing**: Distributes traffic across multiple worker processes.
- **SSL/TLS Termination**: Manages HTTPS, encrypting traffic between clients and the server.
- **Serving Static Files**: Can serve static assets more efficiently.
- **Single Point of Entry**: Allows you to run both the backend and frontend under a single domain name (e.g., `yourapp.com/api` and `yourapp.com/`).

This example uses **Nginx on Linux**. A similar setup can be achieved with other web servers like Apache or on Windows using IIS.

1.  **Install Nginx:**
    ```bash
    sudo apt install -y nginx
    ```

2.  **Create an Nginx Configuration File:**
    Create a new configuration file for your app:
    ```bash
    sudo nano /etc/nginx/sites-available/equity_research
    ```

3.  **Add the following configuration:**
    Replace `your_domain.com` with your actual domain or server IP address.

    ```nginx
    server {
        listen 80;
        server_name your_domain.com;

        # Redirect HTTP to HTTPS
        location / {
            return 301 https://$host$request_uri;
        }
    }

    server {
        listen 443 ssl;
        server_name your_domain.com;

        # SSL Certificate paths (replace with your actual paths)
        # Use Let's Encrypt for free SSL certificates
        ssl_certificate /etc/letsencrypt/live/your_domain.com/fullchain.pem;
        ssl_certificate_key /etc/letsencrypt/live/your_domain.com/privkey.pem;

        # Proxy requests to the Streamlit frontend
        location / {
            proxy_pass http://127.0.0.1:8501;
            proxy_http_version 1.1;
            proxy_set_header Upgrade $http_upgrade;
            proxy_set_header Connection "upgrade";
            proxy_set_header Host $host;
            proxy_set_header X-Real-IP $remote_addr;
            proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
            proxy_set_header X-Forwarded-Proto $scheme;
        }

        # Proxy requests to the FastAPI backend
        location /api {
            proxy_pass http://127.0.0.1:8000;
            proxy_set_header Host $host;
            proxy_set_header X-Real-IP $remote_addr;
            proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
            proxy_set_header X-Forwarded-Proto $scheme;
        }
    }
    ```

4.  **Enable the site and restart Nginx:**
    ```bash
    sudo ln -s /etc/nginx/sites-available/equity_research /etc/nginx/sites-enabled/
    sudo nginx -t  # Test the configuration
    sudo systemctl restart nginx
    ```

### 5.3. Running as a Background Service

To ensure the applications run continuously and restart automatically on failure or server reboot, you should run them as system services.

#### 5.3.1. On Linux (with systemd)

1.  **Create a service file for the FastAPI backend:**
    ```bash
    sudo nano /etc/systemd/system/fastapi_app.service
    ```
    Add the following content, replacing `<path_to_project>` and `<user>`:
    ```ini
    [Unit]
    Description=Gunicorn instance for Indian Equity Research Assistant
    After=network.target

    [Service]
    User=<user>
    Group=www-data
    WorkingDirectory=<path_to_project>/indian-equity-research-assistant
    Environment="PATH=<path_to_project>/indian-equity-research-assistant/venv/bin"
    ExecStart=<path_to_project>/indian-equity-research-assistant/venv/bin/gunicorn -w 4 -k uvicorn.workers.UvicornWorker src.api.main:app

    [Install]
    WantedBy=multi-user.target
    ```

2.  **Create a service file for the Streamlit frontend:**
    ```bash
    sudo nano /etc/systemd/system/streamlit_app.service
    ```
    Add the following content:
    ```ini
    [Unit]
    Description=Streamlit instance for Indian Equity Research Assistant
    After=network.target

    [Service]
    User=<user>
    Group=www-data
    WorkingDirectory=<path_to_project>/indian-equity-research-assistant
    Environment="PATH=<path_to_project>/indian-equity-research-assistant/venv/bin"
    ExecStart=<path_to_project>/indian-equity-research-assistant/venv/bin/streamlit run src/streamlit_app.py --server.port 8501 --server.headless true

    [Install]
    WantedBy=multi-user.target
    ```

3.  **Start and enable the services:**
    ```bash
    sudo systemctl daemon-reload
    sudo systemctl start fastapi_app
    sudo systemctl start streamlit_app
    sudo systemctl enable fastapi_app
    sudo systemctl enable streamlit_app
    ```

#### 5.3.2. On Windows (with NSSM)

The Non-Sucking Service Manager (NSSM) is a great tool for running applications as Windows services.

1.  **Download NSSM** from [nssm.cc](https://nssm.cc/download).
2.  Extract `nssm.exe` to a location in your PATH.
3.  **Install the backend service:**
    ```cmd
    nssm install FastAPIApp "C:\path\to\your\project\venv\Scripts\python.exe" "C:\path\to\your\project\run_backend.py"
    ```
4.  **Install the frontend service:**
    ```cmd
    nssm install StreamlitApp "C:\path\to\your\project\venv\Scripts\streamlit.exe" "run src/streamlit_app.py"
    ```
5.  **Start the services** from the Windows Services application (`services.msc`).

## 6. Scaling the Application

As usage grows, you may need to scale the application to handle more traffic.

### 6.1. Scaling the FastAPI Backend

-   **Vertical Scaling**: Increase the server's CPU and RAM. This is the simplest approach but has physical limits.
-   **Horizontal Scaling**: Add more servers running the FastAPI application.
    -   Place your servers behind a load balancer (Nginx can do this).
    -   This requires a centralized database instead of SQLite. You would need to migrate to a database like **PostgreSQL** or **MySQL**.
    -   Update the `DATABASE_URL` in your `.env` file to point to the new database.

### 6.2. Scaling the Streamlit Frontend

-   Streamlit maintains a WebSocket connection for each user, which can be resource-intensive.
-   You can run multiple instances of the Streamlit app on different ports (e.g., 8501, 8502) and use Nginx to load balance between them.

## 7. Monitoring and Logging

### 7.1. Application Logging

-   **FastAPI/Gunicorn**: Gunicorn logs access and error information to standard output. When running as a `systemd` service, these logs can be viewed using:
    ```bash
    sudo journalctl -u fastapi_app -f
    ```
-   **Streamlit**: Streamlit also logs to the console. You can view its logs with:
    ```bash
    sudo journalctl -u streamlit_app -f
    ```

### 7.2. System Monitoring

-   Use standard system monitoring tools like `htop` (Linux) or Task Manager (Windows) to monitor CPU and memory usage.
-   For more advanced monitoring, consider setting up a dedicated monitoring stack like **Prometheus** and **Grafana**.

## 8. Maintenance and Updates

### 8.1. Backing Up the Database

Since you are using SQLite, backing up is as simple as copying the database file.

```bash
cp data/equity_research.db /path/to/backups/equity_research_$(date +%F).db
```

Set up a cron job (Linux) or a scheduled task (Windows) to automate this process.

### 8.2. Deploying Application Updates

1.  Navigate to the project directory.
2.  Pull the latest code changes from your Git repository:
    ```bash
    git pull
    ```
3.  Activate the virtual environment.
4.  Install any new dependencies:
    ```bash
    pip install -r requirements.txt
    ```
5.  If there are database schema changes, you will need to run a migration script (using a tool like Alembic, which would need to be integrated).
6.  Restart the application services:
    **On Linux:**
    ```bash
    sudo systemctl restart fastapi_app
    sudo systemctl restart streamlit_app
    ```
    **On Windows:**
    -   Restart the `FastAPIApp` and `StreamlitApp` services from `services.msc`.

## 9. Troubleshooting

### Issue: 502 Bad Gateway in Nginx

-   This usually means Nginx cannot connect to your backend (Gunicorn/Streamlit).
-   Check if the services are running: `sudo systemctl status fastapi_app`.
-   Ensure the ports in the Nginx config match the ports your applications are running on.
-   Check the Nginx error logs: `tail -f /var/log/nginx/error.log`.

### Issue: Streamlit App "Please wait..." indefinitely

-   This often indicates that the frontend cannot connect to the backend API.
-   Ensure the FastAPI backend is running and accessible.
-   Check the browser's developer console (F12) for network errors.
-   Verify the `API_URL` in the Streamlit code (`src/ui/*.py`) is correct for your production setup (it should point to your public domain, e.g., `https://your_domain.com/api/v1`).

### Issue: Permission Errors

-   Ensure the user running the Gunicorn/Streamlit services has the correct permissions to read the project files and write to the `data` directory.
-   On Linux, you can set permissions with:
    ```bash
    sudo chown -R <user>:www-data /path/to/project
    sudo chmod -R 775 /path/to/project/data
    ```

## 10. Security Best Practices

### 10.1. Environment Variables

-   **Never commit `.env` files to version control.** Always use `.env.example` as a template.
-   **Use strong, random values** for `SECRET_KEY`. You can generate one using Python:
    ```python
    import secrets
    print(secrets.token_urlsafe(32))
    ```
-   **Rotate your API keys regularly** and never share them with unauthorized personnel.

### 10.2. HTTPS/SSL

-   **Always use HTTPS in production.** Use a free SSL certificate from [Let's Encrypt](https://letsencrypt.org/).
-   **Set up automatic certificate renewal** using Certbot:
    ```bash
    sudo apt install certbot python3-certbot-nginx
    sudo certbot certonly --nginx -d your_domain.com
    ```

### 10.3. Firewall Configuration

-   **Only expose necessary ports** to the internet. For example:
    -   Port 80 (HTTP) - for redirecting to HTTPS
    -   Port 443 (HTTPS) - for secure web traffic
    -   Do not expose ports 8000 or 8501 directly to the internet; use Nginx as a reverse proxy.

### 10.4. Database Security

-   **Back up your SQLite database regularly.** Store backups in a secure location.
-   **Consider migrating to PostgreSQL or MySQL** for production deployments, as these offer more advanced security features.

## 11. Performance Optimization

### 11.1. Gunicorn Worker Configuration

The number of workers affects how many concurrent requests your application can handle. A good starting point is:

```
workers = (2 * number_of_cpu_cores) + 1
```

For example, on a 4-core system, use 9 workers.

### 11.2. Nginx Caching

You can configure Nginx to cache responses from your backend, reducing load:

```nginx
proxy_cache_path /var/cache/nginx levels=1:2 keys_zone=my_cache:10m;

location /api {
    proxy_cache my_cache;
    proxy_cache_valid 200 10m;
    proxy_pass http://127.0.0.1:8000;
}
```

### 11.3. Database Optimization

-   **Periodically vacuum the SQLite database** to reclaim space:
    ```bash
    sqlite3 data/equity_research.db "VACUUM;"
    ```
-   **Create indexes** on frequently queried columns to speed up queries.

## 12. Deployment Checklist

Before going live, ensure you have completed the following:

- [ ] Python 3.11 installed and verified
- [ ] Virtual environment created and activated
- [ ] All dependencies installed from `requirements.txt`
- [ ] `.env` file configured with production values
- [ ] Database initialized with `python -m src.database.init_db`
- [ ] FastAPI backend tested and running with Gunicorn/Waitress
- [ ] Streamlit frontend tested and running
- [ ] Nginx reverse proxy configured and tested
- [ ] SSL/HTTPS certificate installed and configured
- [ ] Firewall rules configured to allow only necessary traffic
- [ ] Application services configured to run on startup (systemd or NSSM)
- [ ] Backup strategy implemented for the SQLite database
- [ ] Monitoring and logging configured
- [ ] DNS records updated to point to your server
- [ ] Load testing performed to ensure the application can handle expected traffic

## 13. Additional Resources

-   **FastAPI Documentation**: [https://fastapi.tiangolo.com/](https://fastapi.tiangolo.com/)
-   **Streamlit Documentation**: [https://docs.streamlit.io/](https://docs.streamlit.io/)
-   **Gunicorn Documentation**: [https://gunicorn.org/](https://gunicorn.org/)
-   **Nginx Documentation**: [https://nginx.org/en/docs/](https://nginx.org/en/docs/)
-   **Let's Encrypt**: [https://letsencrypt.org/](https://letsencrypt.org/)
-   **NSSM (Non-Sucking Service Manager)**: [https://nssm.cc/](https://nssm.cc/)

## 14. Support and Troubleshooting

If you encounter issues during deployment:

1.  **Check the logs** first. Most issues are evident from the error messages in the logs.
2.  **Review the relevant documentation** for the tool you are having issues with (FastAPI, Streamlit, Gunicorn, Nginx, etc.).
3.  **Consult the project's GitHub issues** to see if others have encountered the same problem.
4.  **Reach out to the development team** with detailed information about your setup and the error messages you are seeing.

---

**Document Version:** 1.0

**Last Updated:** February 28, 2026

**Author:** Manus AI

This guide is provided as-is for deployment and operational guidance. Always test thoroughly in a staging environment before deploying to production.
