import sqlite3
import datetime
import os

def create_database():

    conn = sqlite3.connect('cpu_data.db')
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS cpu_usage (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT NOT NULL,
            cpu_percent REAL NOT NULL
        )
    ''')
    
    cursor.execute('''
        CREATE INDEX IF NOT EXISTS idx_timestamp 
        ON cpu_usage (timestamp)
    ''')
    
    conn.commit()
    conn.close()
    print("База данных создана")

def test_database():

    conn = sqlite3.connect('cpu_data.db')
    cursor = conn.cursor()
    
    test_time = datetime.datetime.now().strftime("%Y-%m-%dT%H:%M:%S")
    cursor.execute(
        "INSERT INTO cpu_usage (timestamp, cpu_percent) VALUES (?, ?)",
        (test_time, 25.5)
    )
    
    cursor.execute("SELECT COUNT(*) FROM cpu_usage")
    count = cursor.fetchone()[0]
    
    conn.commit()
    conn.close()
    
    print(f"Тестовая запись добавлена. Всего записей в базе: {count}")

if __name__ == "__main__":
    create_database()
    test_database()