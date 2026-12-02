"""طبقة تخزين SQLite."""

import sqlite3
import sys
from contextlib import contextmanager
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path

if getattr(sys, "frozen", False):
    APP_DIR = Path(sys.executable).resolve().parent
else:
    APP_DIR = Path(__file__).resolve().parent.parent
DB_PATH = APP_DIR / "history.db"


@dataclass
class HistoryEntry:
    id: int | None
    raw_number: str
    is_valid: bool
    country: str | None
    operator: str | None
    formatted: str | None
    created_at: str
    note: str | None = None


class HistoryDB:
    def __init__(self, path: Path = DB_PATH):
        self.path = path
        self._init_db()

    def _connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(self.path)
        conn.row_factory = sqlite3.Row
        return conn

    @contextmanager
    def _session(self):
        """جلسة آمنة: commit/rollback تلقائي وإغلاق مضمون للاتصال."""
        conn = self._connect()
        try:
            with conn:
                yield conn
        finally:
            conn.close()

    def _init_db(self):
        with self._session() as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS history (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    raw_number TEXT NOT NULL,
                    is_valid INTEGER NOT NULL,
                    country TEXT,
                    operator TEXT,
                    formatted TEXT,
                    note TEXT,
                    created_at TEXT NOT NULL
                )
            """)
            cols = [r["name"] for r in conn.execute("PRAGMA table_info(history)")]
            if "note" not in cols:
                conn.execute("ALTER TABLE history ADD COLUMN note TEXT")

    def _row_to_entry(self, r: sqlite3.Row) -> HistoryEntry:
        columns = r.keys()
        has_note = "note" in columns
        return HistoryEntry(
            id=r["id"],
            raw_number=r["raw_number"],
            is_valid=bool(r["is_valid"]),
            country=r["country"],
            operator=r["operator"],
            formatted=r["formatted"],
            created_at=r["created_at"],
            note=r["note"] if has_note else None,
        )

    def add(self, raw_number, is_valid, country, operator, formatted) -> HistoryEntry:
        now = datetime.now().isoformat(timespec="seconds")
        with self._session() as conn:
            cur = conn.execute(
                "INSERT INTO history (raw_number, is_valid, country, operator, formatted, created_at) VALUES (?, ?, ?, ?, ?, ?)",
                (raw_number, int(is_valid), country, operator, formatted, now),
            )
            entry_id = cur.lastrowid
        return HistoryEntry(entry_id, raw_number, is_valid, country, operator, formatted, now, None)

    def all(self) -> list[HistoryEntry]:
        with self._session() as conn:
            rows = conn.execute("SELECT * FROM history ORDER BY id DESC").fetchall()
        return [self._row_to_entry(r) for r in rows]

    def get(self, entry_id: int) -> HistoryEntry | None:
        with self._session() as conn:
            row = conn.execute("SELECT * FROM history WHERE id = ?", (entry_id,)).fetchone()
        return self._row_to_entry(row) if row else None

    def update_note(self, entry_id: int, note: str | None) -> None:
        with self._session() as conn:
            conn.execute("UPDATE history SET note = ? WHERE id = ?", (note, entry_id))

    def delete(self, entry_id: int) -> None:
        with self._session() as conn:
            conn.execute("DELETE FROM history WHERE id = ?", (entry_id,))

    def clear(self) -> None:
        with self._session() as conn:
            conn.execute("DELETE FROM history")
