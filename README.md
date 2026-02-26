# No Hello Slackbot

A Slack bot that auto-replies to people who DM you a bare "Hi" without actually asking a question. Inspired by [nohello.net](https://nohello.net).

The bot uses **escalating sass** — first-time offenders get a polite nudge, repeat offenders get progressively roasted. Offense history is persisted in Postgres, so nobody gets a clean slate.

## Features

- **DM-only** — only triggers in direct messages, never in channels
- **Greeting detection** — catches "hi", "hello", "hey", "yo", "good morning", and variants
- **Escalating responses** — three tiers (Mild → Medium → Savage) based on offense count
- **Persistent tracking** — offense counts stored in Postgres (Neon), survive restarts and redeploys
- **Configurable cooldown** — won't spam the same person within a time window
- **Allowlist** — exempt specific users (your boss, your mom, etc.)
- **Socket Mode** — no public URL required
- **Docker-ready** — one-command deploy to any cloud platform

## Escalation Tiers

| Offenses | Tier | Vibe |
|---|---|---|
| 1–2 | **Mild** | Friendly nudge, benefit of the doubt |
| 3–5 | **Medium** | Gloves off, but HR-safe |
| 6+ | **Savage** | Professionally devastating |

## Setup

### 1. Create a Slack App

1. Go to [api.slack.com/apps](https://api.slack.com/apps) → **Create New App** → **From scratch**
2. Name it (e.g. "No Hello Bot") and select your workspace

**Socket Mode:**
1. Left sidebar → **Socket Mode** → toggle **On**
2. Create an App-Level Token with `connections:write` scope
3. Copy the token (starts with `xapp-`) — this is your `SLACK_APP_TOKEN`

**Permissions:**
1. Left sidebar → **OAuth & Permissions**
2. Add **Bot Token Scopes**: `chat:write`, `im:history`, `im:read`

**Events:**
1. Left sidebar → **Event Subscriptions** → toggle **On**
2. Under **Subscribe to bot events**, add: `message.im`
3. Click **Save Changes**

**Install:**
1. Left sidebar → **Install App** → **Install to Workspace** → **Allow**
2. Copy the **Bot User OAuth Token** (starts with `xoxb-`) — this is your `SLACK_BOT_TOKEN`

### 2. Set Up Neon Database

1. Go to [neon.tech](https://neon.tech) and create a project (or use an existing one)
2. Go to **Dashboard** → **Connection Details**
3. Copy the connection string — this is your `DATABASE_URL`

The bot auto-creates its table on first run. No manual SQL needed.

### 3. Deploy to Railway (recommended)

[Railway](https://railway.com) runs your bot 24/7 with zero infrastructure management.

1. Push this repo to GitHub
2. Go to [railway.com](https://railway.com) → **New Project** → **Deploy from GitHub Repo**
3. Select your repo
4. Go to your service → **Variables** and add:

   | Variable | Value |
   |---|---|
   | `SLACK_BOT_TOKEN` | `xoxb-...` |
   | `SLACK_APP_TOKEN` | `xapp-...` |
   | `DATABASE_URL` | `postgresql://...` (from Neon) |
   | `ALLOWLIST_USER_IDS` | *(optional)* comma-separated user IDs |
   | `COOLDOWN_SECONDS` | `120` *(optional, this is the default)* |

5. Railway auto-detects the Dockerfile and deploys. Done.

Every push to GitHub will auto-redeploy.

### Alternative: Run with Docker locally

```bash
git clone https://github.com/YOUR_USERNAME/no-hello-slackbot.git
cd no-hello-slackbot

cp .env.example .env
# Edit .env with your tokens and database URL

docker compose up -d --build
```

```bash
docker compose logs -f     # Watch logs
docker compose down        # Stop
docker compose restart     # Restart
```

### Alternative: Run without Docker

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

cp .env.example .env
# Edit .env with your tokens and database URL

python app.py
```

## Configuration

All config is via environment variables:

| Variable | Default | Description |
|---|---|---|
| `SLACK_BOT_TOKEN` | *(required)* | Bot User OAuth Token (`xoxb-...`) |
| `SLACK_APP_TOKEN` | *(required)* | App-Level Token for Socket Mode (`xapp-...`) |
| `DATABASE_URL` | *(required)* | Postgres connection string (from Neon) |
| `ALLOWLIST_USER_IDS` | *(empty)* | Comma-separated Slack user IDs to never respond to |
| `COOLDOWN_SECONDS` | `120` | Seconds before the bot can respond to the same user again. `0` to disable. |

### Finding Slack User IDs

Click on someone's profile in Slack → **More** (three dots) → **Copy member ID**.

## Project Structure

```
├── app.py              # Entry point — Slack event handler
├── config.py           # Environment variables and settings
├── db.py               # Postgres connection and queries
├── tracker.py          # Per-user offense tracking and escalation logic
├── messages.py         # Response pool (MILD / MEDIUM / SAVAGE tiers)
├── requirements.txt    # Python dependencies
├── Dockerfile          # Container image
├── docker-compose.yml  # Local Docker deployment
├── .env.example        # Template for environment variables
└── .gitignore
```

## Customization

**Edit responses:** Open `messages.py` and edit the `MILD`, `MEDIUM`, and `SAVAGE` lists.

**Change escalation thresholds:** In `config.py`:
```python
TIER_MEDIUM_THRESHOLD = 3   # Offenses before MILD → MEDIUM
TIER_SAVAGE_THRESHOLD = 6   # Offenses before MEDIUM → SAVAGE
```

**Change greeting detection:** Edit `GREETING_PATTERN` in `config.py`.

## Uninstalling

If you need to remove the bot entirely:

1. **Stop the bot:**
   - **Railway:** Go to your project → click the service → **Settings** → **Delete Service**
   - **Docker:** Run `docker compose down`
   - **Manual:** Stop the `python app.py` process

2. **Remove from Slack:**
   - Go to [api.slack.com/apps](https://api.slack.com/apps)
   - Select your No Hello Bot app
   - Scroll to the bottom of **Basic Information**
   - Click **Delete App**

3. **Clean up the database (optional):**
   - In your Neon dashboard, open the **SQL Editor** and run:
     ```sql
     DROP TABLE offenses;
     ```

After deleting the Slack app, the bot will immediately stop responding even if the process is still running.

## License

MIT
