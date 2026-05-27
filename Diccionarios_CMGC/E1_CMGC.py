# Ejercicio 1
# Camen Mishell Grajeda Chaicoj
# Diccionario en Python

monedas = {'Euro': '€', 'Dollar': '$', 'Yen': '¥', 'Quetzal': 'Q' }
moneda = input(" Introduce una divisa: ")
print(monedas.get(moneda.title(), " La divisa no esta. "))

