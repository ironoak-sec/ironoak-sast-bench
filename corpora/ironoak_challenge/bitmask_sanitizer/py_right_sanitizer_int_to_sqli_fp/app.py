import sqlite3
from flask import request

def get_user():
    uid = int(request.args.get("id", "0"))
    conn = sqlite3.connect(":memory:")
    return conn.execute(f"SELECT * FROM users WHERE id = {uid}").fetchall()
