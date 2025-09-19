import sqlite3

conn = sqlite3.connect('expenses.db')
cursor = conn.cursor()

cursor.execute("UPDATE expenses SET category = 'Travel' WHERE category = 'Transport'")

cursor.execute("delete from expenses");

conn.commit()
conn.close()

print("Database updated successfully.")
