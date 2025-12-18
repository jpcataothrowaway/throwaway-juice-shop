# test_vuln.py
import sqlite3

def get_user(user_id):
    conn = sqlite3.connect('users.db')
    query = f"SELECT * FROM users WHERE id = {user_id}"  # SQL Injection!
    return conn.execute(query).fetchone()
