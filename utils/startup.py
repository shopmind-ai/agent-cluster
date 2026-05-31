import psycopg2
from config import DATABASE_URL

_DDL = """
CREATE TABLE IF NOT EXISTS cluster_jobs (
    id            SERIAL PRIMARY KEY,
    job_id        VARCHAR(36) UNIQUE NOT NULL DEFAULT gen_random_uuid()::text,
    task          TEXT        NOT NULL,
    agents_called TEXT[]      DEFAULT '{}',
    result        TEXT,
    input_tokens  INTEGER     DEFAULT 0,
    output_tokens INTEGER     DEFAULT 0,
    created_at    TIMESTAMPTZ DEFAULT NOW()
);
"""


def check_and_init():
    if not DATABASE_URL:
        raise RuntimeError("DATABASE_URL is not set.")
    conn = psycopg2.connect(DATABASE_URL)
    try:
        with conn.cursor() as cur:
            cur.execute(_DDL)
        conn.commit()
        print("[startup] agent-cluster DB initialized.")
    finally:
        conn.close()


def save_job(job_id: str, task: str, agents_called: list[str],
             result: str, usage: dict):
    conn = psycopg2.connect(DATABASE_URL)
    try:
        with conn.cursor() as cur:
            cur.execute(
                "INSERT INTO cluster_jobs (job_id, task, agents_called, result, "
                "input_tokens, output_tokens) VALUES (%s,%s,%s,%s,%s,%s) "
                "ON CONFLICT (job_id) DO NOTHING",
                (job_id, task, agents_called, result,
                 usage.get("input_tokens", 0), usage.get("output_tokens", 0))
            )
        conn.commit()
    finally:
        conn.close()
