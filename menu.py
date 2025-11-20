from Datos import Datos






while True:
    print("---------------------MENU--------------------")
    print("Insertar datos (1)")
    print("Buscar persona (2)")
    opcion = input("Digite el numero de la opcion que deasea usar: ")
    if opcion =="1":
        nombre = input("digite el nombre: ")
        apellido = input("digite el apellido: ")
        edad = input("digite el edad: ")
        ciudad = input("digite la ciudad: ")
        da = Datos(nombre,apellido,ciudad,nombre)
        da.nombre = nombre
        da.apellido = apellido
        da.edad = edad
        da.ciudad = ciudad
        da.mostrar
    elif opcion == "2":
        print(da.mostrar)
        
        

        
        



