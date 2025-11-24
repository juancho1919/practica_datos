class Datos:
    def __init__(self, nombre, apellido, edad, ciudad):
        self.nombre = nombre
        self.apellido = apellido
        self.edad = edad
        self.ciudad = ciudad


# Aqui se pone lista única para guardar todas las personas
listadatos = []

def agregar_persona(nombre, apellido, edad, ciudad):
    persona = Datos(nombre, apellido, edad, ciudad)
    listadatos.append(persona)

def mostrar_personas():
    if not listadatos:
        print("No hay datos registrados.")
    else:
        for persona in listadatos:
            # Aquí se acceden directamente a los atributos
            print(f"{persona.nombre} {persona.apellido}, {persona.edad} años, vive en {persona.ciudad}")

    


   

    