from typing import List

class Datos:
    def __init__(self,nombre,apellido,edad,ciudad):
        self.apellido = apellido
        self.edad = edad
        self.ciudad = ciudad
        self.nombre = nombre


    def g_nombre(self,listanombre):
        listanombre = []  
        listanombre.append(self.nombre)
           
    
    def g_apellido(self,listaapellido):
        listaapellido = []
        listaapellido.append(self.apellido)
    
    def g_edad(self,listaedad):
        listaedad = []
        listaedad.append(self.edad)
    
    def g_ciudad(self,listaciudad):
        listaciudad = []
        listaciudad.append(self.ciudad)

    def guardar(self,listadatos,listanombre,listaapellido,listaedad,listaciudad):
        listadatos = []
        listadatos.append(listaciudad,listanombre,listaapellido,listaedad)

    def mostrar(self,listadatos):
        for person in listadatos:
         if isinstance (person,Datos):
             
            print(person)

    

    


   

    