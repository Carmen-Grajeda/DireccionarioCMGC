# Ejercicio 6
# Carmen Mishel Grajeda Chaicoj
# Diccionario en Python


persona = {}
continuar = True
while continuar:
    clave = input(" ¿Qué dato quieres introducir?")
    valor = input(clave + ':')
    persona[clave] = valor
    print(persona)
    continuar = input(" ¿Quieres añadir más informacion (SI/NO)?") == 'SI'




