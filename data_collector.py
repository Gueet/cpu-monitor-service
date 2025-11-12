import sqlite3
import psutil
import time
import datetime
import signal
import sys

def get_cpu_usage():

    return psutil.cpu_percent(interval=1)

def save_to_database(cpu_percent):

    timestamp = datetime.datetime.now().strftime("%Y-%m-%dT%H:%M:%S")
    
    conn = sqlite3.connect('cpu_data.db')
    cursor = conn.cursor()
    
    cursor.execute(
        "INSERT INTO cpu_usage (timestamp, cpu_percent) VALUES (?, ?)",
        (timestamp, cpu_percent)
    )
    
    conn.commit()
    conn.close()
    
    print(f"[{timestamp}] CPU: {cpu_percent:.1f}%")

def stop_collecting(signal_num, frame):

    print("Все данные сохранены в базе")
    sys.exit(0)

def start_collecting():

    print("мониторинг CPU")
    
    signal.signal(signal.SIGINT, stop_collecting)
    
    try:
        while True:
            cpu_usage = get_cpu_usage()
            save_to_database(cpu_usage)
            time.sleep(5)
            
    except KeyboardInterrupt:
        stop_collecting(None, None)

if __name__ == "__main__":
    start_collecting()