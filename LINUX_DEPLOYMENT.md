# Linux Deployment Guide: Indian Equity Research Assistant

**Author:** Manus AI

**Date:** February 28, 2026

**Version:** 1.0

---

## 1. Introduction

This guide provides Linux-specific instructions for deploying the Indian Equity Research Assistant on Ubuntu/Debian systems. It includes systemd service files, shell scripts, and best practices for production deployment.

## 2. System Requirements for Linux

| Component | Requirement |
| :--- | :--- |
| **Operating System** | Ubuntu 20.04 LTS, 22.04 LTS, or Debian 11+ |
| **Processor** | 2+ cores (4+ recommended) |
| **RAM** | 4 GB minimum (8 GB recommended) |
| **Storage** | 10 GB free space (SSD recommended) |
| **Python** | 3.11.x |

## 3. Step-by-Step Installation

### 3.1. Update System Packages

```bash
sudo apt update
sudo apt upgrade -y
```

### 3.2. Install Python 3.11

```bash
sudo apt install -y software-properties-common
sudo add-apt-repository ppa:deadsnakes/ppa
sudo apt update
sudo apt install -y python3.11 python3.11-venv python3.11-dev build-essential
```

Verify the installation:

```bash
python3.11 --version
```

### 3.3. Install Git

```bash
sudo apt install -y git
```

### 3.4. Clone the Project

```bash
cd /opt  # or your preferred installation directory
sudo git clone <repository_url>
sudo chown -R $USER:$USER indian-equity-research-assistant
cd indian-equity-research-assistant
```

### 3.5. Create and Activate Virtual Environment

```bash
python3.11 -m venv venv
source venv/bin/activate
```

### 3.6. Install Dependencies

```bash
pip install -r requirements.txt
pip install gunicorn
```

### 3.7. Configure Environment Variables

```bash
cp .env.example .env
nano .env
```

Update the following values:

```
ANTHROPIC_API_KEY="your_claude_pro_api_key"
DATABASE_URL="sqlite:///./data/equity_research.db"
SECRET_KEY="your_random_secret_key_here"
ALGORITHM="HS256"
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

Save and exit (Ctrl+X, then Y, then Enter).

### 3.8. Initialize the Database

```bash
python -m src.database.init_db
```

## 4. Running the Application

### 4.1. Development Mode

For testing and development:

```bash
# Terminal 1: Backend
source venv/bin/activate
uvicorn src.api.main:app --reload

# Terminal 2: Frontend
source venv/bin/activate
streamlit run src/streamlit_app.py
```

### 4.2. Production Mode with Gunicorn

Create a shell script named `run_production.sh`:

```bash
#!/bin/bash

# Activate virtual environment
source venv/bin/activate

# Run Gunicorn with 4 workers
gunicorn -w 4 -k uvicorn.workers.UvicornWorker \
    --bind 127.0.0.1:8000 \
    --access-logfile - \
    --error-logfile - \
    src.api.main:app
```

Make it executable:

```bash
chmod +x run_production.sh
```

## 5. Systemd Service Files

### 5.1. Create FastAPI Service File

Create `/etc/systemd/system/fastapi_app.service`:

```bash
sudo nano /etc/systemd/system/fastapi_app.service
```

Add the following content (replace `/opt/indian-equity-research-assistant` with your actual path):

```ini
[Unit]
Description=FastAPI Backend for Indian Equity Research Assistant
After=network.target
StartLimitIntervalSec=0

[Service]
Type=simple
Restart=always
RestartSec=10
User=ubuntu
Group=www-data
WorkingDirectory=/opt/indian-equity-research-assistant
Environment="PATH=/opt/indian-equity-research-assistant/venv/bin"
ExecStart=/opt/indian-equity-research-assistant/venv/bin/gunicorn \
    -w 4 \
    -k uvicorn.workers.UvicornWorker \
    --bind 127.0.0.1:8000 \
    --access-logfile - \
    --error-logfile - \
    src.api.main:app

[Install]
WantedBy=multi-user.target
```

### 5.2. Create Streamlit Service File

Create `/etc/systemd/system/streamlit_app.service`:

```bash
sudo nano /etc/systemd/system/streamlit_app.service
```

Add the following content:

```ini
[Unit]
Description=Streamlit Frontend for Indian Equity Research Assistant
After=network.target fastapi_app.service
StartLimitIntervalSec=0

[Service]
Type=simple
Restart=always
RestartSec=10
User=ubuntu
Group=www-data
WorkingDirectory=/opt/indian-equity-research-assistant
Environment="PATH=/opt/indian-equity-research-assistant/venv/bin"
ExecStart=/opt/indian-equity-research-assistant/venv/bin/streamlit run \
    src/streamlit_app.py \
    --server.port 8501 \
    --server.headless true

[Install]
WantedBy=multi-user.target
```

### 5.3. Enable and Start Services

```bash
sudo systemctl daemon-reload
sudo systemctl enable fastapi_app.service
sudo systemctl enable streamlit_app.service
sudo systemctl start fastapi_app.service
sudo systemctl start streamlit_app.service
```

### 5.4. Check Service Status

```bash
sudo systemctl status fastapi_app.service
sudo systemctl status streamlit_app.service
```

View logs:

```bash
sudo journalctl -u fastapi_app.service -f
sudo journalctl -u streamlit_app.service -f
```

## 6. Nginx Reverse Proxy Setup

### 6.1. Install Nginx

```bash
sudo apt install -y nginx
```

### 6.2. Create Nginx Configuration

Create `/etc/nginx/sites-available/equity_research`:

```bash
sudo nano /etc/nginx/sites-available/equity_research
```

Add the following configuration (replace `your_domain.com` with your actual domain):

```nginx
upstream fastapi_backend {
    server 127.0.0.1:8000;
}

upstream streamlit_frontend {
    server 127.0.0.1:8501;
}

server {
    listen 80;
    server_name your_domain.com www.your_domain.com;
    return 301 https://$host$request_uri;
}

server {
    listen 443 ssl http2;
    server_name your_domain.com www.your_domain.com;

    # SSL Certificate Configuration (using Let's Encrypt)
    ssl_certificate /etc/letsencrypt/live/your_domain.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/your_domain.com/privkey.pem;

    # SSL Security Headers
    ssl_protocols TLSv1.2 TLSv1.3;
    ssl_ciphers HIGH:!aNULL:!MD5;
    ssl_prefer_server_ciphers on;

    # Gzip Compression
    gzip on;
    gzip_types text/plain text/css application/json application/javascript;

    # Proxy to Streamlit Frontend
    location / {
        proxy_pass http://streamlit_frontend;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    # Proxy to FastAPI Backend
    location /api {
        proxy_pass http://fastapi_backend;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

### 6.3. Enable the Site

```bash
sudo ln -s /etc/nginx/sites-available/equity_research /etc/nginx/sites-enabled/
sudo nginx -t  # Test configuration
sudo systemctl restart nginx
```

## 7. SSL Certificate Setup (Let's Encrypt)

### 7.1. Install Certbot

```bash
sudo apt install -y certbot python3-certbot-nginx
```

### 7.2. Obtain Certificate

```bash
sudo certbot certonly --nginx -d your_domain.com -d www.your_domain.com
```

### 7.3. Auto-Renewal

Let's Encrypt certificates expire after 90 days. Set up automatic renewal:

```bash
sudo systemctl enable certbot.timer
sudo systemctl start certbot.timer
```

Check renewal status:

```bash
sudo certbot renew --dry-run
```

## 8. Backup and Maintenance

### 8.1. Create a Backup Script

Create `backup.sh`:

```bash
#!/bin/bash

BACKUP_DIR="/backups/equity_research"
DB_FILE="/opt/indian-equity-research-assistant/data/equity_research.db"
DATE=$(date +%Y-%m-%d_%H-%M-%S)

mkdir -p $BACKUP_DIR
cp $DB_FILE $BACKUP_DIR/equity_research_$DATE.db

# Keep only the last 30 backups
ls -t $BACKUP_DIR/equity_research_*.db | tail -n +31 | xargs rm -f

echo "Backup completed: $BACKUP_DIR/equity_research_$DATE.db"
```

Make it executable:

```bash
chmod +x backup.sh
```

### 8.2. Schedule Backups with Cron

```bash
crontab -e
```

Add the following line to run backups daily at 2 AM:

```
0 2 * * * /opt/indian-equity-research-assistant/backup.sh
```

## 9. Monitoring and Logging

### 9.1. View Application Logs

```bash
# FastAPI logs
sudo journalctl -u fastapi_app.service -f

# Streamlit logs
sudo journalctl -u streamlit_app.service -f

# Nginx logs
tail -f /var/log/nginx/access.log
tail -f /var/log/nginx/error.log
```

### 9.2. System Monitoring

Monitor system resources:

```bash
htop  # Interactive process viewer
df -h  # Disk usage
free -h  # Memory usage
```

## 10. Updating the Application

```bash
cd /opt/indian-equity-research-assistant
git pull
source venv/bin/activate
pip install -r requirements.txt
sudo systemctl restart fastapi_app.service
sudo systemctl restart streamlit_app.service
```

## 11. Troubleshooting

### Issue: 502 Bad Gateway

Check if services are running:

```bash
sudo systemctl status fastapi_app.service
sudo systemctl status streamlit_app.service
```

View error logs:

```bash
sudo journalctl -u fastapi_app.service -n 50
```

### Issue: Permission Denied

Ensure proper permissions:

```bash
sudo chown -R ubuntu:www-data /opt/indian-equity-research-assistant
sudo chmod -R 755 /opt/indian-equity-research-assistant
sudo chmod -R 775 /opt/indian-equity-research-assistant/data
```

### Issue: Port Already in Use

Check what's using the port:

```bash
sudo lsof -i :8000
sudo lsof -i :8501
```

Kill the process if necessary:

```bash
sudo kill -9 <PID>
```

## 12. Performance Tuning

### 12.1. Adjust Gunicorn Workers

Edit the systemd service file and change the worker count:

```
-w 8  # For 4-core systems, use (2*cores)+1 = 9
```

### 12.2. Increase File Descriptors

Edit `/etc/security/limits.conf` and add:

```
* soft nofile 65535
* hard nofile 65535
```

Restart the system for changes to take effect.

### 12.3. Enable Nginx Caching

Add to the Nginx configuration:

```nginx
proxy_cache_path /var/cache/nginx levels=1:2 keys_zone=my_cache:10m;

location /api {
    proxy_cache my_cache;
    proxy_cache_valid 200 10m;
    proxy_pass http://fastapi_backend;
}
```

---

**Document Version:** 1.0

**Last Updated:** February 28, 2026

**Author:** Manus AI
