"""
Objetivos:
- Definir una clase dentro de otra clase.
- Comprobar la relación entre las instancias externa e interna.
"""


class Externa:
  def __init__(self):
    self.nombre = "Clase Externa"

  class Interna:
    def __init__(self):
      self.nombre = "Clase Interna"

    def mostrar(self):
      print("Esta es la clase interna")

# Antes de ejecutar, piensa si Interna puede acceder automáticamente al
# atributo nombre de la instancia externa.
externa = Externa()
interna = externa.Interna()
interna.mostrar()

# RETOS
# 1. Muestra externa.nombre e interna.nombre.
# 2. Crea Interna mediante Externa.Interna() y compara el resultado.
# 3. Pasa la instancia externa al constructor de Interna.
# 4. Haz que mostrar() pueda utilizar el nombre de la instancia externa.
