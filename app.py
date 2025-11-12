from flask import Flask, jsonify, render_template
import sqlite3
import datetime

app = Flask(__name__)

def calculate_minute_averages(data):

    if not data:
        return []
    
    minute_groups = {}
    
    for timestamp, cpu_percent in data:
        minute_key = timestamp[:16]
    
        if minute_key not in minute_groups:
            minute_groups[minute_key] = []
        
        minute_groups[minute_key].append(cpu_percent)
    
    averages = []
    for minute, values in minute_groups.items():
        avg_cpu = sum(values) / len(values)
        averages.append({
            'time': minute + ":00",
            'cpu': round(avg_cpu, 2)
        })
    
    return averages

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/cpu-data')
def get_cpu_data():

    one_hour_ago = (datetime.datetime.now() - datetime.timedelta(hours=1)).strftime("%Y-%m-%dT%H:%M:%S")
    
    conn = sqlite3.connect('cpu_data.db')
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT timestamp, cpu_percent 
        FROM cpu_usage 
        WHERE timestamp >= ? 
        ORDER BY timestamp
    ''', (one_hour_ago,))
    
    data = cursor.fetchall()
    conn.close()
    
    average_data = calculate_minute_averages(data)
    
    result = {
        'momentary': [{'time': row[0], 'cpu': row[1]} for row in data],
        'averages': average_data
    }
    
    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True)