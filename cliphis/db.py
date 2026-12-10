import sqlite3
from pathlib import Path
from contextlib import closing

DATA_DIR = Path.home() / "Library" / "Application Support" / "cliphis"
DB_PATH = DATA_DIR / "history.db"

if DATA_DIR.is_symlink() or DB_PATH.is_symlink():
    raise RuntimeError("Unexpected symbolic link")

def init_db():
    DATA_DIR.mkdir(mode=0o700, parents=True, exist_ok=True)
    DATA_DIR.chmod(0o700)

    with closing(sqlite3.connect(DB_PATH)) as conn:
        DB_PATH.chmod(0o600)
        conn.execute("PRAGMA journal_mode=WAL")

        conn.execute("""
            CREATE TABLE IF NOT EXISTS history (
                id INTEGER PRIMARY KEY,
                content BLOB NOT NULL,
                content_type TEXT NOT NULL,
                byte_size INTEGER NOT NULL CHECK(byte_size = length(content)),
                created_at TEXT NOT NULL
            )
        """)

        conn.commit()


if __name__ == "__main__":
    init_db()