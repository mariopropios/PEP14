"""
Objetivos:
- Crear y consultar atributos de instancia.
- Modificar el estado de un objeto.
- Utilizar un argumento con valor predeterminado.
"""


class Persona:
    def __init__(self, nombre, edad, nacionalidad="española"):
        self.nombre = nombre
        self.edad = edad
        self.nacionalidad = nacionalidad

# Antes de ejecutar, predice qué valores tendrá alumna y cuál cambiará.
alumna = Persona("Ana", 20, "argentina")
print(alumna.nombre)
print(alumna.nacionalidad)
alumna.edad = 22
print(alumna.edad)

# RETOS
# 1. Crea una persona sin indicar la nacionalidad.
# 2. Añade un atributo ciudad y muéstralo.
# 3. Consulta alumna.__dict__ y explica el resultado.
# 4. Intenta acceder a un atributo inexistente y estudia el error.
