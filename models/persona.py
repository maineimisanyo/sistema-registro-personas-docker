class Persona:
    def __init__(self, nombre, apellido, cedula, edad): # constructor con atributos
        self.nombre = nombre
        self.apellido = apellido
        self.cedula = cedula
        self.edad = edad

    def mostrar(self): # metodo para mostrar los atributos
        print(f"Nombre: {self.nombre} Apellido: {self.apellido}, Cedula: {self.cedula}, Edad: {self.edad}")

# objeto persona con atributos y metodo para mostrar los atributos 

    