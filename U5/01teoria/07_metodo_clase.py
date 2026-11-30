"""
Objetivos:
- Comprender el parámetro cls y los métodos de clase.
- Llevar la cuenta de las instancias creadas.
"""


class Rectangulo:
    lados = 4  # Atributo de clase
    rectangulos = 0  # Atributo de clase para contar instancias

    def __init__(self, base, altura):
        self.base = base  # Atributo de instancia
        self.altura = altura  # Atributo de instancia
        Rectangulo.rectangulos += 1  # Incrementar el contador de instancias
      
    def area(self):
        return self.base * self.altura
   
    @classmethod
    def contar_rectangulos(cls):
        return cls.rectangulos
    
    
# Antes de ejecutar, predice el valor del contador después de crear cada objeto.
rectangulo1 = Rectangulo(5, 10)
rectangulo2 = Rectangulo(3, 6)
rectangulo3 = Rectangulo(4, 8)

print(Rectangulo.__name__)  # Salida: Rectangulo
print(type(rectangulo1).__name__)  # Salida: Rectangulo
print(Rectangulo.__base__)  # Salida: <class 'object'>
print(Rectangulo.contar_rectangulos())  # Salida: 3

# RETOS
# 1. Consulta el contador antes de crear ningún rectángulo.
# 2. Crea una cuarta instancia y vuelve a consultar el contador.
# 3. Sustituye Rectangulo.rectangulos por type(self).rectangulos en __init__.
# 4. Investiga qué sucede con el contador al crear una subclase.
