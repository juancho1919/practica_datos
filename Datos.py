class Datos:
    def __init__(self, nombre, apellido, edad, ciudad):
        self.nombre = nombre
        self.apellido = apellido
        self.edad = edad
        self.ciudad = ciudad


# Aqui se pone lista única para guardar todas las personas
listadatos = []
#Aqui todos los datos se agregan a la lista
def agregar_persona(nombre, apellido, edad, ciudad):
    persona = Datos(nombre, apellido, edad, ciudad)
    listadatos.append(persona)

def mostrar_personas():
    #aqui si no hay nada muestra que no se han registrado los datos
    if not listadatos:
        print("No hay datos registrados.")
    else:
        for persona in listadatos:
            # Aquí se acceden directamente a los atributos y se muestran las personas
            print(f"{persona.nombre} {persona.apellido}, {persona.edad} años, vive en {persona.ciudad}")

    


   

    