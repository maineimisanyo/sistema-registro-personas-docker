from database.db import conectar
import psycopg2.errors

class PersonaModel:
    def __init__(self):   # constructor que recibe la conexion y el cursor
        
        self.conn, self.cursor = conectar() # extrae o desempaqueta lo q devuelve la funcion conectar()

    def guardar(self, persona):     # guardar persona en la base de datos
        try:
            self.cursor.execute("""  
            INSERT INTO personas (nombre, apellido, cedula, edad)
            VALUES (%s, %s, %s, %s)     
            """, (persona.nombre, persona.apellido, persona.cedula, persona.edad)) # los %s son placeholders para evitar inyeccion SQL
            
            self.conn.commit() # confirmar y actualizar los cambios en la base de datos

        except psycopg2.errors.UniqueViolation:
            print("La cedula ya esta registrada")
            self.conn.rollback() # rollback sirve para deshacer los cambios en caso de error


    def cedula_existe(self, cedula):
        if len(cedula) != 8 or not cedula.isdigit():
            return False
        self.cursor.execute("SELECT 1 FROM personas WHERE cedula = %s", (cedula,))
        return self.cursor.fetchone() is not None    # si encuentra algo devuelve true, sino false
    
    def obtener_todas(self):                 # obtener todas las personas de la base de datos
        self.cursor.execute("SELECT * FROM personas")
        return self.cursor.fetchall()        # devuelve una lista de tuplas
        # fetchall() obtiene todos los resultados de la consulta

    def cerrar_conexion(self): # cerrar conexion a la base de datos
        self.cursor.close()
        self.conn.close()      # cerrar el cursor y la conexion
        

