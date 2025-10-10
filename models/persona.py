class Persona:
    def __init__(self, nombre, apellido, cedula, edad):
        self.nombre = nombre
        self.apellido = apellido
        self.cedula = cedula
        self.edad = edad

    def mostrar(self):
        print(f"Nombre: {self.nombre} Apellido: {self.apellido}, Cedula: {self.cedula}, Edad: {self.edad}")



    