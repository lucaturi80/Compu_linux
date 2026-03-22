#robot barista

print("Barista: -Hola, bienvenida al bar")

# la funcion input() sirve para que podamos escribir en la terminal y guarde lo que escribamos
# la variable donde queremos que se guarde el input la definimos como la funcion input
# 

nombre = input("cual es tu nombre? \n-")

print("Barista: -Hola " + nombre + ", gracias por venir al bar hoy")

menu = "te de frutos rojos \nte verde \ncafe con leche \ncapuchino \nvodka"

print("En el menu de hoy tenemos: \n" + menu)

eleccion = input("Que vas a querer para tomar?\n")

print("Barista: -Perfecto " + nombre + ", aca tenes tu " + eleccion)






