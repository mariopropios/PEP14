"""
Objetivos:
- Comprender cuándo utilizar un método estático.
- Distinguir entre self, cls y la ausencia de ambos parámetros.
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

    @staticmethod
    def es_mayor_de_edad(edad):
        return edad >= 18


# Antes de ejecutar, explica por qué es_mayor_de_edad() no necesita acceder
# ni a una instancia concreta ni a la propia clase.
alumna = Persona("Ana", 20, "argentina")
print(Persona.es_mayor_de_edad(alumna.edad))  # Salida: True

# RETOS
# 1. Invoca el método estático desde alumna y compara el resultado.
# 2. Prueba los valores límite 17 y 18.
# 3. Añade un método estático edad_valida() para edades entre 0 y 120.
