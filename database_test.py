import sqlite3

conn = sqlite3.connect("weather_log.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS logs (
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               city TEXT,
               temperature REAL,
               timestamp TEXT
               )
               """)
conn.commit()
conn.close()

print("Database created!")