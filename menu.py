from Datos import agregar_persona
from Datos import mostrar_personas




while True:
    print("---------------------MENU--------------------")
    print("Insertar datos (1)")
    print("Buscar persona (2)")
    print("Modificar persona (3)")
    print("Salir (4)")
    opcion = input("Digite el numero de la opcion que deasea usar: ")
    if opcion =="1":
        nombre = input("digite el nombre: ")
        apellido = input("digite el apellido: ")
        documento = int(input("digite el documento: "))

        
        edad = int(input("digite el edad: "))
        #aqui se agrega una condicion para que se ingrese una edad aceptada
        while True:
            if edad < 0 and edad > 120:
                print("edad no valida")
            else:
                print("edad valida")
            break
        ciudad = input("digite la ciudad: ")
        agregar_persona(nombre, apellido, edad, ciudad)
    elif opcion == "2":
        mostrar_personas()
    
    elif opcion == "3":
        print("Modificar persona")


    elif opcion == "4":
        print("Saliendo del programa...")
        break

    else:
        print("Opción inválida, intenta de nuevo.")
        
        

        
        



