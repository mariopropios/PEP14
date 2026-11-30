class Animal:
    def __init__(self, nombre, especie, edad, id_chip, peso):
        self.__nombre = nombre
        self.__especie = especie
        self.__edad = edad
        self.__id_chip = id_chip
        self.__peso = peso

    # GETTER/SETTER (chip)
    @property
    def id_chip(self):
        return self.__id_chip

    @id_chip.setter
    def id_chip(self, nuevo_id):
        if not isinstance(nuevo_id, str):
            raise TypeError("El id_chip debe ser una cadena de texto (str).")

        if nuevo_id.strip() == "":
            raise ValueError(
                "El id_chip no puede estar vacío ni contener solo espacios."
            )

        self.__id_chip = nuevo_id

    # GETTER/SETTER (peso)
    @property
    def peso(self):
        return self.__peso

    @peso.setter
    def peso(self, nuevo_peso):
        if not isinstance(nuevo_peso, (int, float)) or isinstance(nuevo_peso, bool):
            raise TypeError("El peso debe ser un número.")

        if nuevo_peso <= 0:
            raise ValueError("El peso debe ser mayor que 0.")

        self.__peso = float(nuevo_peso)

    @peso.deleter
    def peso(self):
        del self.__peso
    
    # MÉTODOS
    def saludar(self):
        print(f"Soy un {self.especie} llamado {self.nombre} y tengo {self.edad}")

    def cumplir_anios(self):
        self.edad += 1


def main():

    animal = Animal("Tacón", "caballo", 23, "1234A")
    print("ID chip inicial:", animal.get_id_chip())

    # Cambio válido
    animal.set_id_chip("1234B")
    print("ID chip actualizado:", animal.get_id_chip())

    # Cambio inválido
    animal.set_id_chip(1)
    print("ID chip actualizado:", animal.get_id_chip())

    # ID final
    print("ID chip final:", animal.get_id_chip())

    # Probar peso (get, set y delete)
    print("Peso inicial:", animal.peso)
    animal.peso = 460.5
    print("Peso actualizado:", animal.peso)

    del animal.peso
    print("Peso eliminado.")

    try:
        print("Intentando mostrar peso:", animal.peso)
    except AttributeError as error:
        print("Error al mostrar peso tras eliminarlo:", error)


if __name__ == "__main__":
    main()
