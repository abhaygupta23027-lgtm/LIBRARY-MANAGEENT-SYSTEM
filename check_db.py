
from database import connect_db

conn = connect_db()
cursor = conn.cursor()

cursor.execute("PRAGMA table_info(books)")

columns = cursor.fetchall()

print("Books Table Columns:")

for column in columns:
    print(column[1])

conn.close()
