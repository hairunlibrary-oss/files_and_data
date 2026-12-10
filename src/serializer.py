import json
from pathlib import Path
import sqlite3
from db_connection import db_connection

with db_connection('users.db') as cursor:
    cursor.execute("SELECT * FROM users")
    rows = cursor.fetchall()
    cols = [col[0] for col in cursor.description]
    data = [dict(zip(cols, row)) for row in rows]

print(json.dumps(data))


