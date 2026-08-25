# 🛡️ System Watchdog

A lightweight, production-ready Python background utility that monitors host system resource utilization (CPU, RAM, Disk) in real-time and dispatches alerts to Discord via webhooks when user-defined thresholds are breached.

[![Run Unit Tests](https://github.com/Percy300/system-watchdog/actions/workflows/test.yml/badge.svg)](https://github.com/Percy300/system-watchdog/actions/workflows/test.yml)
![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

---

## 🌟 Key Features

* **Real-Time Resource Tracking:** Uses `psutil` to collect precise CPU, RAM, and storage utilization metrics.
* **Discord Webhook Integration:** Leverages structured Discord embeds for clear, actionable critical alerts.
* **Alert Throttling & Cooldown:** Implements an in-memory timestamp tracker to prevent webhook notification spam during prolonged resource spikes.
* **Environment-Based Configuration:** Separates sensitive credentials and thresholds from application logic using `python-dotenv`.
* **Structured Logging:** Replaces standard print statements with Python's native `logging` module for production log aggregators.
* **Automated Testing:** Fully unit-tested using `pytest` and `unittest.mock` to verify alert dispatch and throttling behavior without hitting live endpoints.

---

## 📁 Repository Architecture

```text
system-watchdog/
├── src/
│   └── watchdog/
│       ├── __init__.py
│       ├── config.py       # Manages environment configuration and defaults
│       ├── logger.py       # Configures standardized application logging
│       └── monitor.py      # Core monitoring runtime & alert dispatch engine
├── tests/
│   ├── __init__.py
│   └── test_monitor.py   # Automated unit tests using pytest & mocking
├── .env.example            # Safe public configuration blueprint
├── .gitignore               # Security rule hiding secrets & virtualenvs
├── pyproject.toml          # Package metadata and test runner path definitions
├── README.md               # Project documentation
└── requirements.txt        # Third-party dependency declarations

Quick Start
Prerequisites
Python 3.10+
Git
A Discord channel with Webhook integration enabled

Installation & Setup
Clone the repository:

Bash
git clone [https://github.com/Percy300/system-watchdog.git](https://github.com/Percy300/system-watchdog.git)
cd system-watchdog

Create and activate a virtual environment (optional but recommended):  
Bash
python -m venv .venv
# On Windows (PowerShell):
.venv\Scripts\activate
# On macOS/Linux:
source .venv/bin/activate

Install dependencies:  
Bash
pip install -r requirements.txt

Configure environment variables:
Copy .env.example to create your local .env file:

Bash
cp .env.example .env
Open .env in a text editor and add your Discord Webhook URL:

Plaintext
DISCORD_WEBHOOK_URL=https://discord.com/api/webhooks/YOUR_ACTUAL_WEBHOOK_URL_HERE

Running the Application
Execute the watchdog module from the project root directory:

Bash
python -m src.watchdog.monitor

Running Unit Tests
Execute the automated test suite with pytest:

Bash
pytest

Security
Sensitive configuration keys, credentials, and live webhook URLs are strictly separated from source control using .env and guarded by .gitignore. Always refer to .env.example when provisioning new deployments.

---

24/7 Service Deployment (Linux systemd)

To run System Watchdog continuously in the background on a Linux server or cloud VM (and auto-restart on system reboots), configure it as a `systemd` service:

1. Create a systemd unit file:
   ```bash
   sudo nano /etc/systemd/system/watchdog.service

Paste the service Configuration (Replace youruser and paths with your host server details):
[Unit]
Description=System Watchdog Resource Monitor
After=network.target

[Service]
Type=simple
User=youruser
WorkingDirectory=/home/youruser/system-watchdog
ExecStart=/home/youruser/system-watchdog/.venv/bin/python -m src.watchdog.monitor
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target

2. Enable and start the service:
Bash
sudo systemctl daemon-reload
sudo systemctl enable --now watchdog

Check status and live logs:
Bash
sudo systemctl status watchdog
journalctl -u watchdog.service -f


Docker Deployment

Run System Watchdog in an isolated container with Docker Compose:

```bash
1. Configure your webhook in .env
cp .env.example .env

2. Build and launch in background
docker compose up -d --build

3. View live logs
docker compose logs -f