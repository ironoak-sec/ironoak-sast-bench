import sqlite3

def run_customer_query(email_filter: str):
    conn = sqlite3.connect(":memory:")
    cur = conn.cursor()
    sql = "SELECT id, name FROM customers WHERE email = '" + email_filter + "'"
    return cur.execute(sql).fetchall()
