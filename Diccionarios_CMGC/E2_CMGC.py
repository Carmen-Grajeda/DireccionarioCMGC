# Ejercicio 1
# Camen Mishell Grajeda Chaicoj
# Diccionario en Python

monedas = {'Euro': '€', 'Dollar': '$', 'Yen': '¥', 'Quetzal': 'Q' }
moneda = input(" Introduce una divisa: ")
if moneda.title() in monedas:
    print(monedas[moneda.title()])
else:
    print(" La divisa no esta. ")