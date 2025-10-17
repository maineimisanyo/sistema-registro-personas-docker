from models.persona import Persona
from models.persona_model import PersonaModel
from helpers import limpiar_terminal
# Todo esto son las funciones q manejan la logica de los modulos del programa
# y se comunican con los modelos y las vistas

def registrar():
    while True:
        print("\n    -- REGISTRAR --")
        cedula = input("\n> Ingrese su cedula: ").strip()
        
        if not cedula.isdigit() or len(cedula)  != 8:           # validacion
            print("> Cantidad de numeros o caracteres invalidos en la cedula")
            continue
        break

    # nombre
    nombre = input("> Ingrese su nombre: ").capitalize()
    while not nombre.isalpha():
        print("> Nombre no valido. Solo se aceptan letras")
        nombre = input("> Ingrese su nombre \n").capitalize()

    # apellido
    apellido = input("> Ingrese su apellido: ").capitalize()
    while not apellido.isalpha():
        print("> Apellido no valido. Solo se aceptan letras")
        apellido = input("> Ingrese su apellido: \n").capitalize()

    # edad
    edad = input("> Ingrese su edad: ")
    while not edad.isdigit() or int(edad) <= 0 or int(edad) > 100:
        print("> Edad no valida")
        edad = input("> Ingrese su edad: \n")

    persona = Persona(nombre, apellido, cedula, edad) 
    modelo = PersonaModel() # instancia del modelo para usar sus metodos

    if modelo.cedula_existe(persona.cedula):
        limpiar_terminal()
        print("> Esta cedula ya esta registrada")
    else:
        limpiar_terminal()
        modelo.guardar(persona)
        print("> Persona registrada con exito!")

    modelo.cerrar_conexion()         
        
#----------------------------------------------------------------------
def mostrar_persona():
    modelo = PersonaModel()
    personas = modelo.obtener_todas()
    
    while True:
        
        print("\n  -- CONSULTAR PERSONAS --")


        print(f"\n> Total de personas registradas: {len(personas)}\n")

        print("1. Ver lista de personas")
        print("2. Buscar persona por cedula")
        print("3. Regresar al menu")
        print("\n> Ingrese una opcion:")

        try:
            opcion = int(input())
        except ValueError:
            print("ERROR. Opcion no valida, solo numeros")
            continue
        
        if opcion <= 0 or opcion > 3:
            print("ERROR. Opcion no valida, intente de nuevo")
            continue
        
        if opcion == 1:  # ver lista de personas
            limpiar_terminal()
            print("\n      -- LISTA --")

            for p in personas:
                print(f"{p[1]} {p[2]} | CÉDULA: {p[3]} | EDAD: {p[4]}") 
            
            input("\n> Presiona ENTER para continuar...")
            limpiar_terminal()
            continue
        
        elif opcion == 2:   # buscar persona por cedula
            while True:
                cedula = input("> Ingrese la cedula a buscar: ").strip()
                #validacion
                if not cedula.isdigit() or len(cedula) != 8:
                    print("\nERROR. Cantidad de numeros o caracteres invalidos en la cedula")
                    continue
                            
                if not modelo.cedula_existe(cedula):   # si la cedula no existe
                    limpiar_terminal()
                    print("ERROR. La cédula NO EXISTE en la base de datos")
                    continue
                    
                
                modelo.cursor.execute("SELECT * FROM personas WHERE cedula = %s", (cedula,))
                persona = modelo.cursor.fetchone()  # fetchone() obtiene una sola fila

                print(f"\n> Resultado de la busqueda:\n{persona[1]} {persona[2]} | Cedula: {persona[3]} | Edad: {persona[4]}")
                break
            # persona es una tupla, accedo a los elementos por su indice
            # fetchone() devuelve una tupla con los datos de la fila
            # si no encuentra nada devuelve None
        
        elif opcion == 3:   # regresar al menu  
            limpiar_terminal()
            print("> Regresando al menu...")
            modelo.cerrar_conexion()
            break        
        
        
#----------------------------------------------------------------------

def modificar_persona():
    modelo = PersonaModel()
    
    while True:
        print("\n   -- MODIFICAR PERSONA --")

        
        cedula = input("> Ingrese la cédula de la persona a modificar: ").strip()
        #validacion
        if not cedula.isdigit() or len(cedula) != 8:
                        print("ERROR. Cantidad de numeros o caracteres invalidos en la cedula")
                        cedula = input("> Ingrese la cedula de la persona a modificar: ").strip()

        if not modelo.cedula_existe(cedula):
            limpiar_terminal()
            print("La cédula NO EXISTE en la base de datos")
            continue
        
        modelo.cursor.execute("SELECT * FROM personas WHERE cedula = %s", (cedula,))
        persona = modelo.cursor.fetchone()  # fetchone() obtiene una sola fila

        print(f"\n> Persona encontrada:\n{persona[1]} {persona[2]} | Cedula: {persona[3]} | Edad: {persona[4]}")

        print("\n > Que desea modificar?")
        print("1. Nombre")
        print("2. Apellido")
        print("3. Edad")
        print("4. Modificar todo")
        print("5. Regresar al menu")
        print("\n> Ingrese una opcion:")

        try:
            opcion = int(input())
        except ValueError:
            limpiar_terminal()
            print("ERROR. Opcion no valida, solo numeros")
            continue

        if opcion <= 0 or opcion > 5:
            limpiar_terminal()
            print("ERROR. Opcion no valida, intente de nuevo")
            continue

        if opcion == 1:  # modificar nombre
            nuevo_nombre = input("> Ingrese el nuevo nombre: ").capitalize()

            while not nuevo_nombre.isalpha():
                print("ERROR. Nombre no valido. Solo se aceptan letras")
                nuevo_nombre = input("> Ingrese su nombre \n").capitalize()
            
            modelo.cursor.execute("UPDATE personas SET nombre = %s WHERE cedula = %s", (nuevo_nombre, cedula))
            modelo.conn.commit()

            limpiar_terminal()
            print("> Nombre modificado exitosamente!")
            print("> Regresando al menu...")
            break

        
        elif opcion == 2:   # modificar apellido
            nuevo_apellido = input("> Ingrese el nuevo apellido: ").capitalize()

            while not nuevo_apellido.isalpha():
                print("ERROR. Apellido no valido. Solo se aceptan letras")
                nuevo_apellido = input("> Ingrese el nuevo apellido \n").capitalize()

            modelo.cursor.execute("UPDATE personas SET apellido = %s WHERE cedula = %s", (nuevo_apellido, cedula))
            modelo.conn.commit()
            
            limpiar_terminal()
            print("> Apellido modificado exitosamente!")
            print("> Regresando al menu...")
            break

        
        elif opcion == 3:   # modificar edad
            nueva_edad = input("> Ingrese la nueva edad: ")
            while not nueva_edad.isdigit() or int(nueva_edad) <= 0 or int(nueva_edad) > 100:
                    print("> Edad no valida")
                    nueva_edad = input("> Ingrese la nueva edad: \n")

            modelo.cursor.execute("UPDATE personas SET edad = %s WHERE cedula = %s", (nueva_edad, cedula))
            modelo.conn.commit()

            limpiar_terminal()
            print("> Edad modificada exitosamente!")
            print("> Regresando al menu...")
            break

        
        elif opcion == 4:   # modificar todo
            while True:
                #NOMBRE
                nuevo_nombre = input("> Ingrese el nuevo nombre: ").capitalize()
                while not nuevo_nombre.isalpha():
                    print("ERROR. Nombre no valido. Solo se aceptan letras")
                    continue

                #APELLIDO
                nuevo_apellido = input("> Ingrese el nuevo apellido: ").capitalize()
                while not nuevo_apellido.isalpha():
                    print("> ERROR. Apellido no valido. Solo se aceptan letras")
                    continue

                #EDAD    
                nueva_edad = input("> Ingrese la nueva edad: ")
                while not nueva_edad.isdigit() or int(nueva_edad) <= 0 or int(nueva_edad) > 100:
                        print("> ERROR. Edad no valida")
                        nueva_edad = input("> Ingrese la nueva edad: \n")
                        continue
                modelo.cursor.execute("UPDATE personas SET nombre = %s, apellido = %s, edad = %s WHERE cedula = %s",
                (nuevo_nombre, nuevo_apellido, nueva_edad, cedula))
                modelo.conn.commit()

                limpiar_terminal()
                print("> Persona modificada exitosamente!")
                print("> Regresando al menu...")
                break
            break
        elif opcion == 5:   # regresar al menu
            limpiar_terminal()
            print("> Regresando al menu...")
            break
        
#----------------------------------------------------------------------

def eliminar_persona():
    modelo = PersonaModel()
    while True:
        print("\n-- ELIMINAR PERSONA --")

        cedula = input("\n> Ingrese la cedula de la persona a eliminar: ").strip()
        #validacion
        
        if not modelo.cedula_existe(cedula):
            limpiar_terminal()
            print("> La cedula NO EXISTE en la base de datos \n> O ha ingresado valores invalidos")
            break

        confirmacion = input(f"> ¿Esta seguro que desea eliminar la persona con cedula {cedula}? (s/n): ").strip().lower()
        
        if confirmacion == 's':
            modelo.cursor.execute("DELETE FROM personas WHERE cedula = %s", (cedula,)) # se coloca coma al final para que lo tome como una tupla
            modelo.conn.commit()
            limpiar_terminal()
            print("> Persona eliminada exitosamente")
            break
        
        elif confirmacion == 'n':
            limpiar_terminal()
            print("> Eliminacion cancelada")
            break
        
        else:
            limpiar_terminal()
            print("ERROR. Opcion no valida, intente de nuevo")
            continue
