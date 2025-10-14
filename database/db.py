import psycopg2   # PostgreSQL adaptador para python
import os
# from sqlalchemy import create_engine

def conectar():
    try:
        conn = psycopg2.connect(
        dbname="registro_usuarios",
        user="postgres",
        password="1234",
        host="localhost",
        port="5432"
    )
        return conn, conn.cursor()
    except Exception as e:
        print(f" Error al conectar: {e}") 

if __name__ == "__main__":
    conn, cursor = conectar()
    print("Conexión exitosa")
    cursor.close()
    conn.close()

# DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://postgres:postgres123@localhost:5432/mydb")
# engine = create_engine(DATABASE_URL)
# psycopg2  es una libreria para conectar python con PostgreSQL

# un cursor es un objeto que permite ejecutar comandos SQL y manejar los resultados

