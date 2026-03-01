# Deployment Documentation Index

This directory contains comprehensive deployment guides for the Indian Equity Research Assistant. Choose the guide that matches your deployment scenario.

## Available Guides

### 1. **NATIVE_DEPLOYMENT_GUIDE.md** (Recommended for Most Users)
A comprehensive, platform-agnostic guide covering:
- System requirements and prerequisites
- Environment setup for both Windows and Linux
- Local development setup
- Production deployment with Gunicorn and Nginx
- Scaling strategies
- Monitoring and logging
- Maintenance and updates
- Troubleshooting

**Best for:** Users who want a complete overview of deployment options.

### 2. **WINDOWS_DEPLOYMENT.md** (Windows Users)
Windows-specific deployment guide including:
- Step-by-step Python and Git installation
- Virtual environment setup
- Batch scripts for easy startup
- Production deployment with Waitress
- Windows Service installation with NSSM
- IIS reverse proxy configuration
- Automated backups with Task Scheduler
- Windows-specific troubleshooting

**Best for:** Windows users who prefer native installation without Docker.

### 3. **LINUX_DEPLOYMENT.md** (Linux Users)
Linux-specific deployment guide including:
- Ubuntu/Debian package installation
- Python 3.11 setup from deadsnakes PPA
- Systemd service files
- Nginx reverse proxy configuration
- Let's Encrypt SSL/TLS setup
- Automated backups with cron
- Performance tuning for Linux
- Linux-specific troubleshooting

**Best for:** Linux/Ubuntu users deploying to production servers.

### 4. **QUICK_START.md** (5-Minute Setup)
Quick reference guide for immediate setup:
- Prerequisites
- 5-minute installation steps
- Common commands
- First steps
- Troubleshooting

**Best for:** Users who want to get started immediately.

### 5. **INSTALLATION_GUIDE.md** (Detailed Windows Setup)
Comprehensive Windows installation guide with:
- System requirements
- Step-by-step installation
- First-time usage
- Detailed troubleshooting
- Support information

**Best for:** Windows users who need detailed step-by-step instructions.

## Quick Decision Tree

```
Are you on Windows?
├─ Yes → WINDOWS_DEPLOYMENT.md
└─ No (Linux/Ubuntu)
   └─ LINUX_DEPLOYMENT.md

Want a quick setup?
└─ QUICK_START.md

Need comprehensive overview?
└─ NATIVE_DEPLOYMENT_GUIDE.md
```

## Deployment Scenarios

### Local Development
- Use **QUICK_START.md** or **INSTALLATION_GUIDE.md**
- Run with `uvicorn` and `streamlit` directly
- Hot-reloading enabled for rapid development

### Single Server Production (Windows)
- Follow **WINDOWS_DEPLOYMENT.md**
- Use Waitress for the backend
- Use NSSM for service management
- Optional: IIS as reverse proxy

### Single Server Production (Linux)
- Follow **LINUX_DEPLOYMENT.md**
- Use Gunicorn for the backend
- Use systemd for service management
- Use Nginx as reverse proxy
- Set up Let's Encrypt SSL

### Multi-Server Production
- Follow **NATIVE_DEPLOYMENT_GUIDE.md** section 6 (Scaling)
- Migrate from SQLite to PostgreSQL/MySQL
- Set up load balancer (Nginx or HAProxy)
- Deploy multiple instances of backend and frontend
- Implement centralized logging and monitoring

## Common Tasks

### Starting the Application
- **Windows**: Double-click `start_backend.bat` and `start_frontend.bat`
- **Linux**: `sudo systemctl start fastapi_app && sudo systemctl start streamlit_app`

### Viewing Logs
- **Windows**: Check the Command Prompt windows
- **Linux**: `sudo journalctl -u fastapi_app -f`

### Stopping the Application
- **Windows**: Close the Command Prompt windows or use `services.msc`
- **Linux**: `sudo systemctl stop fastapi_app && sudo systemctl stop streamlit_app`

### Backing Up the Database
- **Windows**: Run `backup_database.bat` or use Task Scheduler
- **Linux**: Run `backup.sh` or use cron

### Updating the Application
1. Stop the services
2. `git pull` to get latest code
3. `pip install -r requirements.txt` to update dependencies
4. Restart the services

## Support Resources

- **FastAPI**: https://fastapi.tiangolo.com/
- **Streamlit**: https://docs.streamlit.io/
- **Gunicorn**: https://gunicorn.org/
- **Nginx**: https://nginx.org/
- **Let's Encrypt**: https://letsencrypt.org/
- **NSSM**: https://nssm.cc/

## Troubleshooting Quick Links

- **502 Bad Gateway**: Check if backend is running
- **"Please wait..." indefinitely**: Verify backend is accessible
- **Port already in use**: Kill the process using the port
- **Module not found**: Ensure virtual environment is activated
- **Permission denied**: Check file permissions

---

**Last Updated:** February 28, 2026

**Author:** Manus AI

For detailed information, refer to the specific guide for your deployment scenario.
