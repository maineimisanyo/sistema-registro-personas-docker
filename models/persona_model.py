from database.db import conectar
import psycopg2.errors
class PersonaModel:
    def __init__(self):   # constructor que recibe la conexion y el cursor
        
        self.conn, self.cursor = conectar()

    def guardar(self, persona):     # guardar persona en la base de datos
        try:
            self.cursor.execute("""
            INSERT INTO personas (nombre, apellido, cedula, edad)
            VALUES (%s, %s, %s, %s)     
            """, (persona.nombre, persona.apellido, persona.cedula, persona.edad))
            
            self.conn.commit()

        except psycopg2.errors.UniqueViolation:
            print("La cedula ya esta registrada")
            self.conn.rollback()


    def cedula_existe(self, cedula):
        if len(cedula) != 8 or not cedula.isdigit():
            return False
        self.cursor.execute("SELECT 1 FROM personas WHERE cedula = %s", (cedula,))
        return self.cursor.fetchone() is not None # q significa esto? # si encuentra algo devuelve true, sino false
    
    def obtener_todas(self):  # obtener todas las personas de la base de datos
        self.cursor.execute("SELECT * FROM personas")
        return self.cursor.fetchall()  # devuelve una lista de tuplas
        # q significa fetchall()? # obtiene todos los resultados de la consulta

    def cerrar_conexion(self): # cerrar conexion a la base de datos
        self.cursor.close()
        self.conn.close()
        

