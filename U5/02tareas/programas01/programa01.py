class Animal:
    def __init__(self, nombre, especie, edad):
        self.__nombre = nombre
        self.__especie = especie
        self.__edad = edad

    # GETTERS
    @property
    def nombre(self):
        return self.__nombre

    @property
    def especie(self):
        return self.__especie

    @property
    def edad(self):
        return self.__edad

    # MÉTODOS
    def saludar(self):
        print(f"Soy un {self.__especie} llamado {self.__nombre} y tengo {self.__edad}")

    def cumplir_anios(self):
        self.__edad += 1


# --- MAIN
