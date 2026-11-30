"""
Objetivos:
- Definir e invocar métodos de instancia.
- Distinguir entre consultar y modificar el estado de un objeto.
"""


class Persona:
    def __init__(self, nombre, edad, nacionalidad="española"):
        self.nombre = nombre
        self.edad = edad
        self.nacionalidad = nacionalidad

    def saluda(self):
        print(f"Mi nombre es {self.nombre}, soy {self.nacionalidad}!")

    def muestra_edad(self):
        print(f"Mi edad es {self.edad} años")

    def cambia_nacionalidad(self, nueva_nacionalidad):
        self.nacionalidad = nueva_nacionalidad

# Antes de ejecutar, identifica qué método modifica el objeto y cuáles
# se limitan a consultar sus atributos.
alumna = Persona("Ana", 20, "argentina")
alumna.saluda()
alumna.muestra_edad()
alumna.cambia_nacionalidad("española")
alumna.saluda()

# RETOS
# 1. Añade un método cumplir_anios() que incremente la edad.
# 2. Cambia saluda() para que devuelva el texto en lugar de imprimirlo.
# 3. Crea dos personas y comprueba que cambiar una no modifica la otra.
