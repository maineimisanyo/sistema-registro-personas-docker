import os
# funcion para borrar terminal

def limpiar_terminal():
    os.system('cls' if os.name == 'nt' else 'clear')
