"""اختبارات طبقة SQLite."""

import sqlite3

from storage.db import HistoryDB


def test_add_returns_entry_with_id(db):
    entry = db.add("+21612345678", True, "تونس", "Ooredoo", "+216 12 345 678")
    assert entry.id is not None and entry.id > 0
    assert entry.raw_number == "+21612345678"
    assert entry.is_valid is True
    assert entry.note is None


def test_add_invalid_number(db):
    entry = db.add("123", False, None, None, None)
    assert entry.is_valid is False
    assert entry.country is None


def test_all_empty_at_start(db):
    assert db.all() == []


def test_all_returns_descending_order(db):
    first = db.add("111", True, "A", "op1", None)
    second = db.add("222", True, "B", "op2", None)
    third = db.add("333", False, "C", "op3", None)
    assert [e.id for e in db.all()] == [third.id, second.id, first.id]


def test_get_existing(db):
    created = db.add("+21612345678", True, "تونس", "Ooredoo", None)
    fetched = db.get(created.id)
    assert fetched is not None and fetched.id == created.id


def test_get_nonexistent(db):
    assert db.get(99999) is None


def test_update_note(db):
    entry = db.add("+21612345678", True, "تونس", None, None)
    db.update_note(entry.id, "رقم العميل الرئيسي")
    assert db.get(entry.id).note == "رقم العميل الرئيسي"


def test_update_note_to_none(db):
    entry = db.add("111", True, "A", None, None)
    db.update_note(entry.id, "ملاحظة")
    db.update_note(entry.id, None)
    assert db.get(entry.id).note is None


def test_update_note_arabic_unicode(db):
    entry = db.add("111", True, "تونس", None, None)
    note = "ملاحظة عربية مع إيموجي 📝 و صيني 你好"
    db.update_note(entry.id, note)
    assert db.get(entry.id).note == note


def test_delete_removes_only_target(db):
    a = db.add("111", True, None, None, None)
    b = db.add("222", True, None, None, None)
    c = db.add("333", True, None, None, None)
    db.delete(b.id)
    ids = [e.id for e in db.all()]
    assert b.id not in ids and a.id in ids and c.id in ids


def test_delete_nonexistent_does_not_crash(db):
    db.add("111", True, None, None, None)
    db.delete(99999)
    assert len(db.all()) == 1


def test_clear_empties_table(db):
    db.add("111", True, None, None, None)
    db.add("222", True, None, None, None)
    db.clear()
    assert db.all() == []


def test_clear_on_empty_db(db):
    db.clear()
    assert db.all() == []


def test_migration_adds_note_to_old_schema(tmp_path):
    db_path = tmp_path / "old.db"
    conn = sqlite3.connect(db_path)
    conn.execute("""
        CREATE TABLE history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            raw_number TEXT NOT NULL,
            is_valid INTEGER NOT NULL,
            country TEXT, operator TEXT, formatted TEXT, created_at TEXT NOT NULL
        )
    """)
    conn.execute(
        "INSERT INTO history (raw_number, is_valid, created_at) VALUES (?, ?, ?)",
        ("+21612345678", 1, "2024-01-01T00:00:00"),
    )
    conn.commit()
    conn.close()
    db = HistoryDB(path=db_path)
    items = db.all()
    assert len(items) == 1 and items[0].note is None


def test_full_crud_cycle(db):
    entry = db.add("+21612345678", True, "تونس", "Ooredoo", "+216 12 345 678")
    assert len(db.all()) == 1
    assert db.get(entry.id).raw_number == "+21612345678"
    db.update_note(entry.id, "عميل مهم")
    assert db.get(entry.id).note == "عميل مهم"
    db.delete(entry.id)
    assert db.all() == [] and db.get(entry.id) is None
