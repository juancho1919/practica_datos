class Datos:
    def __init__(self, nombre, apellido, documento, edad, ciudad):
        self.nombre = nombre
        self.apellido = apellido
        self.documento = documento
        self.edad = edad
        self.ciudad = ciudad


# Aqui se pone lista única para guardar todas las personas
listadatos = []
#Aqui todos los datos se agregan a la lista
def agregar_persona(nombre, apellido, documento, edad, ciudad):
    persona = Datos(nombre, apellido, documento, edad, ciudad)
    listadatos.append(persona)

def mostrar_personas():
    #aqui si no hay nada muestra que no se han registrado los datos
    if not listadatos:
        print("No hay datos registrados.")
    else:
        for persona in listadatos:
            # Aquí se acceden directamente a los atributos y se muestran las personas
            print(f"{persona.nombre} {persona.apellido}, identificada con el documento {persona.documento}, tiene {persona.edad} años y vive en {persona.ciudad}")

def buscar_por_documento(documento_buscado: int):
    for persona in listadatos:
        if persona.documento == documento_buscado:
            return persona
    return None

def modificar_persona(self, nuevo_nombre, nuevo_apellido, nueva_edad, nueva_ciudad):
    persona_a_modificar = self.buscar_por_documento(documento_buscado)
    if persona_a_modificar:
        print(f"Persona a modificar: {persona_a_modificar.nombre}")

        nombre_nuevo = input(f"El nombre actual es: {persona.nombre}")
        nuevo_apellido = input(f"El apellido actual es: {persona.apellido}")
        nuevo_documento = input(f"El documento actual es: {persona.documento}")
        nueva_edad = input(f"La edad actual es: {persona.edad}")
        nueva_ciudad = input(f"La ciudad actual es: {persona.ciudad}:")
        if nombre_nuevo:
        persona.nombre = nuevo_nombre
        persona.apellido = nuevo_apellido
        persona.documento = nuevo_documento
        persona.edad = nueva_edad
        persona.ciudad = nueva_ciudad


     
    


   

    