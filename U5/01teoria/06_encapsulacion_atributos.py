"""
Objetivos:
- Comprender el encapsulamiento y el name mangling.
- Acceder a un atributo privado mediante métodos getter y setter.
- Sobrecargar operadores de comparación.
"""


class Persona:
    def __init__(self, nombre, edad, dni, nacionalidad="española"):
        self.nombre = nombre
        self.edad = edad
        self.__dni = dni  # Atributo privado
        self.nacionalidad = nacionalidad


    def saluda(self):
        print(f"Mi nombre es {self.nombre}, soy {self.nacionalidad}!")

    def muestra_edad(self):
        print(f"Mi edad es {self.edad} años")

    def cambia_nacionalidad(self, nueva_nacionalidad):
        self.nacionalidad = nueva_nacionalidad

    def get_dni(self):
        return self.__dni
    
    def set_dni(self, nuevo_dni):
        self.__dni = nuevo_dni

    def __eq__(self, otra):
        return self.edad == otra.edad

    def __lt__(self, otra):
        return self.edad < otra.edad
    
    def __gt__(self, otra):
        return self.edad > otra.edad
    
   
# Antes de ejecutar, predice si se puede acceder directamente a __dni y qué
# criterio se utilizará para comparar las dos personas.
alumna1 = Persona("Ana", 20, "12345678A", "argentina")
alumna2 = Persona("Bea", 22, "87654321B", "chilena")    

print(alumna1._Persona__dni)  # Acceso al atributo privado mediante name mangling


print(alumna1==alumna2)  # Salida: False
print(alumna1 < alumna2)  # Salida: True
print(alumna1 > alumna2)  # Salida: False

# RETOS
# 1. Consulta y modifica el DNI utilizando get_dni() y set_dni().
# 2. Intenta acceder a alumna1.__dni y explica el error.
# 3. Muestra alumna1.__dict__ e identifica el nombre real del atributo.
# 4. Haz que las comparaciones comprueben si el otro objeto es una Persona.
