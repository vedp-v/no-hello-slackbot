import logging
import psycopg2
from psycopg2.extras import RealDictCursor

from config import DATABASE_URL

logger = logging.getLogger("no-hello-bot")

_conn = None


def _get_conn():
    global _conn
    if _conn is None or _conn.closed:
        _conn = psycopg2.connect(DATABASE_URL, cursor_factory=RealDictCursor)
        _conn.autocommit = True
    return _conn


def init_db():
    conn = _get_conn()
    with conn.cursor() as cur:
        cur.execute("""
            CREATE TABLE IF NOT EXISTS offenses (
                user_id     TEXT PRIMARY KEY,
                count       INTEGER NOT NULL DEFAULT 0,
                last_roast  TIMESTAMP WITH TIME ZONE
            )
        """)
    logger.info("Database initialized.")


def get_offense(user_id: str) -> dict | None:
    conn = _get_conn()
    with conn.cursor() as cur:
        cur.execute(
            "SELECT count, last_roast FROM offenses WHERE user_id = %s",
            (user_id,),
        )
        return cur.fetchone()


def upsert_offense(user_id: str) -> int:
    """Increment offense count and update last_roast. Returns new count."""
    conn = _get_conn()
    with conn.cursor() as cur:
        cur.execute(
            """
            INSERT INTO offenses (user_id, count, last_roast)
            VALUES (%s, 1, NOW())
            ON CONFLICT (user_id) DO UPDATE
                SET count = offenses.count + 1,
                    last_roast = NOW()
            RETURNING count
            """,
            (user_id,),
        )
        return cur.fetchone()["count"]
