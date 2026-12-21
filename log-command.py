#!/usr/bin/env python3
"""Append a command to the private command-log database.

Usage:
    python log-command.py "the command text"
    python log-command.py --init   # create the database only

The database (command-log.db) is gitignored and must never be committed.
"""
import sqlite3
import sys
import os
from datetime import datetime, timezone

DB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "command-log.db")


def init(conn):
    conn.execute(
        """CREATE TABLE IF NOT EXISTS commands (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            ts TEXT NOT NULL,
            command TEXT NOT NULL,
            source TEXT
        )"""
    )
    conn.commit()


def main():
    conn = sqlite3.connect(DB)
    init(conn)
    if len(sys.argv) >= 2 and sys.argv[1] == "--init":
        print("initialized", DB)
        conn.close()
        return
    if len(sys.argv) < 2:
        print("usage: log-command.py \"command text\"", file=sys.stderr)
        sys.exit(1)
    command = " ".join(sys.argv[1:])
    source = os.environ.get("COMMAND_SOURCE", "manual")
    conn.execute(
        "INSERT INTO commands (ts, command, source) VALUES (?, ?, ?)",
        (datetime.now(timezone.utc).isoformat(), command, source),
    )
    conn.commit()
    conn.close()


if __name__ == "__main__":
    main()