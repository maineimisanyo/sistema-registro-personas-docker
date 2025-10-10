from database.db import conectar

conn, cursor = conectar()

cursor.execute("""
CREATE TABLE IF NOT EXISTS personas (
    id SERIAL PRIMARY KEY,
    nombre VARCHAR(50),
    apellido VARCHAR(50),
    cedula VARCHAR(10) UNIQUE,  
    edad INTEGER
)

""")

conn.commit()
conn.close()
print("Tabla creada exitosamente.")