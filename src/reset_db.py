import os
import sqlite3

DB_PATH = "onboarding.db"
# 1. If DB_PATH exists, delete it

if os.path.exists(DB_PATH):
    os.remove(DB_PATH)
# 2. Connect to DB_PATH and create a cursor

cursor = sqlite3.connect(DB_PATH).cursor()

# 3. Turn foreign keys on
cursor.execute("PRAGMA foreign_keys = O)
# 4. Open sql/schema.sql, read it, run it with executescript()

with open ("src/schema.sql") as f:
    cursor.executescript(f.read())

# 5. Same for sql/seed.sql
with open ("src/seed.sql") as f:
    cursor.executescript(f.read())