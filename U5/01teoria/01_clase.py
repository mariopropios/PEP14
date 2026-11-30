"""
Objetivos:
- Comprender qué son una clase y un objeto.
- Comprobar el tipo y la pertenencia de un objeto a una clase.
"""


class Persona:
    pass

# Antes de ejecutar, piensa qué mostrará cada print y por qué Persona
# también se considera una subclase de object.
persona= Persona()
print(type(persona)) # <class '__main__.Persona'>
print(isinstance(persona, Persona)) # True
print(isinstance(persona, object)) # True

# RETOS
# 1. Crea una segunda instancia y comprueba si persona is persona2.
# 2. Muestra el identificador de ambos objetos mediante id().
# 3. Añade otra clase y comprueba isinstance() con objetos de distinto tipo.
