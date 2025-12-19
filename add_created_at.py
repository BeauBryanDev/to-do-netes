#!/usr/bin/env python3
import os, shutil, sqlite3
from datetime import datetime

DB = os.path.join(os.path.dirname(__file__), "notes.sqlite")

def backup():
    bak = DB + ".bak"
    shutil.copy2(DB, bak)
    print("Backup created:", bak)

def add_column(conn):
    try:
        conn.execute("ALTER TABLE notes ADD COLUMN created_at DATETIME DEFAULT (CURRENT_TIMESTAMP)")
        print("Added column: created_at (with DEFAULT CURRENT_TIMESTAMP)")
    except sqlite3.OperationalError as e:
        msg = str(e).lower()
        if "duplicate column name" in msg or "already exists" in msg:
            print("Column already exists; skipping ALTER TABLE.")
        else:
            raise

def update_existing(conn):
    ts = datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S")
    conn.execute("UPDATE notes SET created_at = ? WHERE created_at IS NULL", (ts,))
    conn.commit()
    print("Updated existing rows to:", ts)

def verify(conn):
    cur = conn.execute("PRAGMA table_info('notes')")
    print("Schema (PRAGMA table_info):")
    for r in cur.fetchall():
        print(r)
    cur = conn.execute("SELECT COUNT(*) FROM notes WHERE created_at IS NULL")
    print("Rows with NULL created_at:", cur.fetchone()[0])

def main():
    if not os.path.exists(DB):
        print("Database not found:", DB)
        return
    backup()
    conn = sqlite3.connect(DB)
    add_column(conn)
    update_existing(conn)
    verify(conn)
    conn.close()

if __name__ == "__main__":
    main()