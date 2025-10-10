from database.db import conectar

conn, cursor = conectar()
cursor.execute("SELECT version();")
print("Conectado a:", cursor.fetchone()[0])
conn.close