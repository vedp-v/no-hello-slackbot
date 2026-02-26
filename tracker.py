import random
from datetime import datetime, timezone

from config import COOLDOWN_SECONDS, TIER_MEDIUM_THRESHOLD, TIER_SAVAGE_THRESHOLD
from db import get_offense, upsert_offense
from messages import MILD, MEDIUM, SAVAGE


class OffenseTracker:
    """Tracks per-user greeting offenses in Postgres and picks an escalating response."""

    def is_on_cooldown(self, user_id: str) -> bool:
        if COOLDOWN_SECONDS <= 0:
            return False
        row = get_offense(user_id)
        if row is None or row["last_roast"] is None:
            return False
        elapsed = (datetime.now(timezone.utc) - row["last_roast"]).total_seconds()
        return elapsed < COOLDOWN_SECONDS

    def record_and_respond(self, user_id: str) -> str:
        count = upsert_offense(user_id)

        if count >= TIER_SAVAGE_THRESHOLD:
            pool = SAVAGE
        elif count >= TIER_MEDIUM_THRESHOLD:
            pool = MEDIUM
        else:
            pool = MILD

        return random.choice(pool)

    def get_offense_count(self, user_id: str) -> int:
        row = get_offense(user_id)
        return row["count"] if row else 0
