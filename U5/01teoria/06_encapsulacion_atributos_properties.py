class Persona:
    def __init__(self, nombre, edad, dni, nacionalidad="española"):
        self.nombre = nombre
        self.edad = edad  # Invoca al setter de edad
        self.dni = dni  # Invoca al setter de dni
        self.nacionalidad = nacionalidad

    def saluda(self):
        print(f"Mi nombre es {self.nombre}, soy {self.nacionalidad}!")

    def muestra_edad(self):
        print(f"Mi edad es {self.edad} años")

    def cambia_nacionalidad(self, nueva_nacionalidad):
        self.nacionalidad = nueva_nacionalidad

    @property
    def edad(self):
        """Devuelve la edad de la persona."""
        return self.__edad

    @edad.setter
    def edad(self, nueva_edad):
        """Modifica la edad si el valor es válido."""
        if nueva_edad < 0:
            raise ValueError("La edad no puede ser negativa")
        self.__edad = nueva_edad

    @property
    def dni(self):
        """Devuelve el DNI de la persona."""
        return self.__dni

    @dni.setter
    def dni(self, nuevo_dni):
        """Modifica el DNI si tiene nueve caracteres."""
        if len(nuevo_dni) != 9:
            raise ValueError("El DNI debe tener 9 caracteres")
        self.__dni = nuevo_dni

    @property
    def es_mayor_de_edad(self):
        """Indica si la persona es mayor de edad; no tiene setter."""
        return self.edad >= 18

    def __eq__(self, otra):
        return self.edad == otra.edad

    def __lt__(self, otra):
        return self.edad < otra.edad

    def __gt__(self, otra):
        return self.edad > otra.edad


# Antes de ejecutar, intenta responder:
# - ¿Qué método se ejecuta al consultar alumna1.dni?
# - ¿Qué método se ejecuta al asignar un valor a alumna1.dni?
# - ¿Qué ocurriría al intentar acceder a alumna1.__dni?
# - ¿Se puede asignar un valor a alumna1.es_mayor_de_edad?

alumna1 = Persona("Ana", 20, "12345678A", "argentina")
alumna2 = Persona("Bea", 22, "87654321B", "chilena")

# El getter se invoca al consultar la propiedad.
print(alumna1.dni)  # Salida: 12345678A

# El setter se invoca al asignar un nuevo valor a la propiedad.
alumna1.dni = "11111111C"
print(alumna1.dni)  # Salida: 11111111C

print(alumna1.es_mayor_de_edad)  # Salida: True

print(alumna1 == alumna2)  # Salida: False
print(alumna1 < alumna2)  # Salida: True
print(alumna1 > alumna2)  # Salida: False

# Comprobaciones automáticas.
assert alumna1.dni == "11111111C"
assert alumna1.edad == 20
assert alumna1.es_mayor_de_edad
assert alumna1 < alumna2
print("Todas las comprobaciones son correctas")

# Provocamos un error de forma deliberada y lo controlamos.
try:
    alumna1.dni = "123"
except ValueError as error:
    print(f"Error controlado: {error}")

# Esta asignación produciría AttributeError porque la propiedad no tiene setter:
# alumna1.es_mayor_de_edad = False


