import os
from dotenv import load_dotenv

load_dotenv()

DISCORD_WEBHOOK_URL = os.getenv("DISCORD_WEBHOOK_URL", "")
CPU_THRESHOLD = float(os.getenv("CPU_THRESHOLD", 80.0))
RAM_THRESHOLD = float(os.getenv("RAM_THRESHOLD", 85.0))
DISK_THRESHOLD = float(os.getenv("DISK_THRESHOLD", 90.0))
CHECK_INTERVAL = int(os.getenv("CHECK_INTERVAL", 5))
COOLDOWN_PERIOD = int(os.getenv("COOLDOWN_PERIOD", 1800))
