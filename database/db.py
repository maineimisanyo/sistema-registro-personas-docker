import psycopg2   # PostgreSQL adaptador para python

# from sqlalchemy import create_engine

def conectar():
    try:
        conn = psycopg2.connect(
        dbname="personas_db",  # cambiar por su base de datos
        user="maineimisanyo",  # cambiar por su usuario de postgres
        password="db1234",  # cambiar por su contraseña de postgres
        host="localhost",
        port="5432"
    )
        return conn, conn.cursor()
    
    except Exception as e:
        print(f" Error al conectar: {e}") 
        return None
if __name__ == "__main__": # si se ejecuta directamente este archivo, se prueba la conexión
    conn, cursor = conectar()
    print("Conexión exitosa")
    cursor.close()
    conn.close()


# psycopg2  es una libreria para conectar python con PostgreSQL

# un cursor es un objeto que permite ejecutar comandos SQL y manejar los resultados

