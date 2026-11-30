"""
Objetivos:
- Comprender cuándo se ejecuta el método __init__.
- Observar que cada instancia ejecuta su propia inicialización.
"""


class Persona:
    def __init__(self):
        print("Estoy viva!")

# Antes de ejecutar, predice cuántas veces aparecerá el mensaje.
persona = Persona() # invoca al constructor __init__

# RETOS
# 1. Crea tres personas y cuenta cuántas veces se ejecuta __init__.
# 2. Añade un parámetro nombre y muestra su valor durante la inicialización.
# 3. Averigua qué ocurre si llamas a Persona sin los argumentos necesarios.
