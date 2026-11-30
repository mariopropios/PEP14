"""
Objetivos:
- Comprender el duck typing de Python.
- Utilizar objetos diferentes que ofrecen el mismo comportamiento.
"""


class Pato:
    def hacer_sonido(self):
        print("Cuac cuac")

class PersonaImitandoPato:
    def hacer_sonido(self):
        print("Cuac... (imitación)")

def hacer_ruido(objeto):
    objeto.hacer_sonido()

# Antes de ejecutar, explica por qué hacer_ruido() acepta ambos objetos sin
# comprobar su clase ni exigir una herencia común.
pato = Pato()
persona = PersonaImitandoPato()

hacer_ruido(pato)    # Cuac cuac
hacer_ruido(persona) # Cuac... (imitación)

# RETOS
# 1. Crea una clase Ganso que también implemente hacer_sonido().
# 2. Pasa a hacer_ruido() un objeto sin ese método y estudia el error.
# 3. Comprueba el método con hasattr() antes de invocarlo.
# 4. Compara este enfoque con la clase abstracta del ejemplo 10.
