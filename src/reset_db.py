import os
import sqlite3
# 1. If DB_PATH exists, delete it
def reset_database():
    DB_PATH = "onboarding.db"

    if os.path.exists(DB_PATH):
        os.remove(DB_PATH)
    # 2. Connect to DB_PATH and create a cursor
    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    # 3. Turn foreign keys on
    cursor.execute("PRAGMA foreign_keys = ON")
    # 4. Open sql/schema.sql, read it, run it with executescript()

    with open ("sql/schema.sql") as f:
        cursor.executescript(f.read())

    # 5. Same for sql/seed.sql
    with open ("sql/seed.sql") as f:
        cursor.executescript(f.read())


    print("Database reset")


    connection.close()




if __name__ == "__main__":
    reset_database()