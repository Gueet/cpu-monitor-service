import sqlite3

conn = sqlite3.connect('cpu_data.db')
cursor = conn.cursor()

cursor.execute('SELECT COUNT(*) FROM cpu_usage')
count = cursor.fetchone()[0]
print(f'Всего записей в базе: {count}')

print('\nПоследние 5 записей:')
cursor.execute('SELECT * FROM cpu_usage ORDER BY id DESC LIMIT 5')
for row in cursor.fetchall():
    print(f'ID: {row[0]}, Time: {row[1]}, CPU: {row[2]:.1f}%')

conn.close()