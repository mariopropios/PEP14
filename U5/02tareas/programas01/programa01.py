class Animal:
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    # MÉTODOS
    def saludar(self):
        print(f"Soy un {self.especie} llamado {self.nombre} y tengo {self.edad}")

    def cumplir_anios(self):
        self.edad += 1


def main():

    animal1 = Animal("tecla","perro",13)
    animal2 = Animal("ratón","gato",4)

    print(f"Nombre: {animal1.nombre} | Especie: {animal1.especie} | Edad: {animal1.edad}")
    print(f"Nombre: {animal2.nombre} | Especie: {animal2.especie} | Edad: {animal2.edad}")
    print("\n")

    # LLAMAMOS A LOS MÉTODOS
    Animal.saludar(animal1)
    Animal.saludar(animal2)
    Animal.cumplir_anios(animal1)
    Animal.cumplir_anios(animal2)

    print(f"\nNueva edad {animal1.nombre}: {animal1.edad} años")
    print(f"Nueva edad animal {animal2.nombre}: {animal2.edad} años")
    print("\n")

    # Cambiamos de nombre
    animal1.nombre = "sanse"
    animal1.saludar()

if __name__ == "__main__":
    main()