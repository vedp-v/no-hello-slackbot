import os
import re
from dotenv import load_dotenv

load_dotenv()

SLACK_BOT_TOKEN = os.environ.get("SLACK_BOT_TOKEN", "")
SLACK_APP_TOKEN = os.environ.get("SLACK_APP_TOKEN", "")
DATABASE_URL = os.environ.get("DATABASE_URL", "")

_raw_allowlist = os.environ.get("ALLOWLIST_USER_IDS", "")
ALLOWLIST_USER_IDS: set[str] = {
    uid.strip() for uid in _raw_allowlist.split(",") if uid.strip()
}

COOLDOWN_SECONDS = int(os.environ.get("COOLDOWN_SECONDS", "120"))

GREETING_PATTERN = re.compile(
    r"^\s*"
    r"(hi+|hey+|hello+|hola|howdy|yo+|sup|heya"
    r"|good\s*(morning|afternoon|evening|day)"
    r"|what'?s\s*up|hii+|helloo+)"
    r"\s*[!.,?~]*\s*$",
    re.IGNORECASE,
)

# Offense thresholds for escalation tiers
TIER_MEDIUM_THRESHOLD = 3   # Offenses before switching from MILD → MEDIUM
TIER_SAVAGE_THRESHOLD = 6   # Offenses before switching from MEDIUM → SAVAGE
