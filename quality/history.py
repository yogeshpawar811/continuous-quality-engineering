import sqlite3
import json
from contextlib import closing
from quality.gates import flaky
def record(path,run_id,decision,tests):
    with closing(sqlite3.connect(path)) as db, db:
        db.execute("CREATE TABLE IF NOT EXISTS runs(id TEXT PRIMARY KEY, decision TEXT NOT NULL, tests TEXT NOT NULL)")
        db.execute("INSERT OR REPLACE INTO runs VALUES(?,?,?)",(run_id,json.dumps(decision),json.dumps(tests)))
def history(path):
    with closing(sqlite3.connect(path)) as db:
        db.execute("CREATE TABLE IF NOT EXISTS runs(id TEXT PRIMARY KEY, decision TEXT NOT NULL, tests TEXT NOT NULL)")
        rows=db.execute("SELECT id,decision,tests FROM runs ORDER BY rowid").fetchall()
    return {"runs":[{"id":r[0],**json.loads(r[1])} for r in rows],"mixed_outcomes":flaky([json.loads(r[2]) for r in rows])}
