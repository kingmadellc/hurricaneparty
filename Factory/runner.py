"""Local bootstrap only. Each reservation consumes a full five-minute slot."""
import json
import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent


def read(name):
    return json.loads((HERE / name).read_text())


def reserve(state, key):
    if key not in read("queue.json"):
        raise ValueError("unknown card")
    card = read(f"cards/{key}.json")
    if card["id"] != key or card["depends"] or card["loop"] != "product":
        raise RuntimeError("only independent product fixtures enabled")
    limit = read("budgets.json")["product"]
    db = sqlite3.connect(state / "leases.db")
    try:
        with db:
            db.execute("BEGIN IMMEDIATE")
            db.execute("CREATE TABLE IF NOT EXISTS runs(card TEXT, started DEFAULT CURRENT_TIMESTAMP)")
            n = db.execute("SELECT count(*) FROM runs WHERE card=?", (key,)).fetchone()[0]+1
            if (n > limit["iterations"] or n*5 > limit["wall_minutes"]
                    or n*5*4 > limit["cpu_hours"]*60 or limit["api_usd"] != 0):
                raise RuntimeError("budget exhausted or unsupported")
            db.execute("INSERT INTO runs(card) VALUES (?)", (key,))
    finally:
        db.close()
    return n
