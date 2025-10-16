from models.persona_model import PersonaModel
from models.persona import Persona
from controllers.controlador import modificar_persona, eliminar_persona

persona = Persona("Juan", "Perez", "12345678", 30)
modelo = PersonaModel()

if modelo.cedula_existe(persona.cedula): 
    print("La cédula ya existe en la base de datos.")

else:
    modelo.guardar(persona)
    print("Persona guardada exitosamente.")

for person in modelo.obtener_todas():
    print(person)

modelo.cerrar_conexion


from controllers.controlador import registrar, mostrar_persona

def menu():
    while True:
        print("\n     -- MENÚ --")
        print("1. Registrar usuario")
        print("2. Consultar personas")
        print("3. Modificar persona")
        print("4. Eliminar persona")
        print("5. Salir del programa")
        print("\n> Ingrese una opcion:")
        
        try:
            opcion = int(input())
        except ValueError:
            print("> Opcion no valida, solo numeros")
            continue
        
        if opcion <= 0 or opcion >= 6:
            print("> Opcion no valida, intente de nuevo")
            continue
        
        if opcion == 1:
            registrar()
        
        elif opcion == 2:
            mostrar_persona()
        elif opcion == 3:
            modificar_persona()

        elif opcion == 4:
            eliminar_persona()
        elif opcion == 5: 
            print("> Saliendo del sistema...")
            modelo.cerrar_conexion()
            break
        else:
            print("> Opcion no valida, intente de nuevo")
            continue
menu()      



