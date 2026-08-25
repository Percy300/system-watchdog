import os
import sys
import time
import psutil
import requests

from .config import (
    DISCORD_WEBHOOK_URL,
    CPU_THRESHOLD,
    RAM_THRESHOLD,
    DISK_THRESHOLD,
    CHECK_INTERVAL,
    COOLDOWN_PERIOD,
)
from .logger import setup_logger

logger = setup_logger("monitor")

last_alert_times = {}

def send_alert(resource_name: str, current_value: float, threshold_value: float):
    current_time = time.time()

    if resource_name in last_alert_times:
        time_since_last_alert = current_time - last_alert_times[resource_name]
        if time_since_last_alert < COOLDOWN_PERIOD:
            remaining_cooldown = int(COOLDOWN_PERIOD - time_since_last_alert)
            logger.warning(
                f"[COOLDOWN] {resource_name} is still high ({current_value}%), "
                f"throttling alerts. {remaining_cooldown}s remaining."
            )
            return

    last_alert_times[resource_name] = current_time
    logger.error(f"[ALERT] {resource_name} usage critical! Current: {current_value}% | Threshold: {threshold_value}%")

    if not DISCORD_WEBHOOK_URL or "YOUR_WEBHOOK" in DISCORD_WEBHOOK_URL:
        logger.warning("Discord alert skipped: Webhook URL is not configured in .env.")
        return

    payload = {
        "username": "System Watchdog",
        "embeds": [
            {
                "title": "CRITICAL SYSTEM ALERT",
                "description": "A system resource has exceeded its configured safe threshold.",
                "color": 15158332,
                "fields": [
                    {"name": "Resource Type", "value": f"**{resource_name}**", "inline": True},
                    {"name": "Current Usage", "value": f"`{current_value}%`", "inline": True},
                    {"name": "Max Threshold", "value": f"`{threshold_value}%`", "inline": True},
                ],
                "footer": {"text": f"Server Time: {time.strftime('%Y-%m-%d %H:%M:%S')}"},
            }
        ],
    }

    try:
        response = requests.post(DISCORD_WEBHOOK_URL, json=payload, timeout=10)
        if response.status_code in (200, 204):
            logger.info("Alert successfully pushed to Discord channel!")
        else:
            logger.error(f"Discord API error code: {response.status_code}")
    except Exception as e:
        logger.error(f"Failed to transmit alert to Discord: {e}")

def monitor_system():
    logger.info("Starting Resource Monitor System...")
    logger.info(f"Thresholds -> CPU: {CPU_THRESHOLD}% | RAM: {RAM_THRESHOLD}% | Disk: {DISK_THRESHOLD}%")

    target_disk_path = "C:\\" if os.name == "nt" else "/"

    try:
        while True:
            cpu_usage = psutil.cpu_percent(interval=None)
            ram_usage = psutil.virtual_memory().percent
            disk_usage = psutil.disk_usage(target_disk_path).percent

            logger.info(f"Status: CPU: {cpu_usage}% | RAM: {ram_usage}% | Disk: {disk_usage}%")

            if cpu_usage > CPU_THRESHOLD:
                send_alert("CPU", cpu_usage, CPU_THRESHOLD)
            if ram_usage > RAM_THRESHOLD:
                send_alert("Memory", ram_usage, RAM_THRESHOLD)
            if disk_usage > DISK_THRESHOLD:
                send_alert("Disk Space", disk_usage, DISK_THRESHOLD)

            time.sleep(CHECK_INTERVAL)

    except KeyboardInterrupt:
        logger.info("Monitoring stopped by user. Exiting safely.")
        sys.exit(0)

if __name__ == "__main__":
    psutil.cpu_percent(interval=1)
    time.sleep(1)
    monitor_system()