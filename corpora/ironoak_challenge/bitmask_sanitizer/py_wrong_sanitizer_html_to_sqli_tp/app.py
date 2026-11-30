import html
import sqlite3
from flask import request

def search_users():
    term = html.escape(request.args.get("q", ""))
    conn = sqlite3.connect(":memory:")
    return conn.execute("SELECT * FROM users WHERE name LIKE '%" + term + "%'").fetchall()
