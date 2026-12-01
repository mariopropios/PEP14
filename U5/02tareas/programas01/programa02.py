class Animal:
    def __init__(self, nombre, especie, edad, id_chip):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad
        self.__id_chip = id_chip

    # GETTER
    def get_id_chip(self):
        return self.__id_chip

    # SETTER
    def set_id_chip(self, nuevo_id):
        if not isinstance(nuevo_id, str):
            raise TypeError("El id_chip debe ser una cadena de texto (str).")

        if nuevo_id == "":
            raise ValueError(
                "El id_chip no puede estar vacío ni contener solo espacios."
            )

        self.__id_chip = nuevo_id

    # MÉTODOS
    def saludar(self):
        print(f"Soy un {self.especie} llamado {self.nombre} y tengo {self.edad}")

    def cumplir_anios(self):
        self.edad += 1


def main():
    try:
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
    except Exception as e:
        print(e)


if __name__ == "__main__":
    main()
