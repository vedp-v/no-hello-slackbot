import logging
from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler

from config import SLACK_BOT_TOKEN, SLACK_APP_TOKEN, DATABASE_URL, GREETING_PATTERN, ALLOWLIST_USER_IDS
from db import init_db
from tracker import OffenseTracker

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("no-hello-bot")

app = App(token=SLACK_BOT_TOKEN)
tracker = OffenseTracker()


@app.event("message")
def handle_message(event, say, client):
    # Only respond to plain new messages (no edits, joins, bot echoes, etc.)
    if event.get("subtype") or event.get("bot_id"):
        return

    # DM-only: Slack DMs have channel_type "im"
    if event.get("channel_type") != "im":
        return

    user_id = event.get("user", "")
    text = event.get("text", "")

    if user_id in ALLOWLIST_USER_IDS:
        return

    if not GREETING_PATTERN.match(text):
        return

    if tracker.is_on_cooldown(user_id):
        logger.info("User %s is on cooldown, skipping.", user_id)
        return

    response = tracker.record_and_respond(user_id)
    count = tracker.get_offense_count(user_id)

    logger.info(
        "Roasting user %s (offense #%d, tier %s)",
        user_id,
        count,
        "SAVAGE" if count >= 6 else "MEDIUM" if count >= 3 else "MILD",
    )

    say(text=response)


if __name__ == "__main__":
    if not SLACK_BOT_TOKEN or not SLACK_APP_TOKEN:
        raise SystemExit(
            "Missing SLACK_BOT_TOKEN or SLACK_APP_TOKEN. "
            "Copy .env.example to .env and fill in your tokens."
        )
    if not DATABASE_URL:
        raise SystemExit(
            "Missing DATABASE_URL. "
            "Add your Neon connection string to .env."
        )
    init_db()
    handler = SocketModeHandler(app, SLACK_APP_TOKEN)
    logger.info("No Hello Bot is running!")
    handler.start()
