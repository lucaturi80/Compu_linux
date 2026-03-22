# el if else funciona parcido a fortran
# la sentencia logica que va despues del if se evalua verdadera o falsa, luego si es verdadera el codigo
# hace lo que va en la linea inmediata inferior, y si es falsa hace lo que va en la linea inferior del else

nombre = input("cual es tu nombre?\n")

if nombre == "marco":
    print("bienvenido ricardo fort, un placer tnerlo hoy")
else:
    print("bienvenido " + nombre + ", un placer tenrlo hoy")
 

# se pueden poner varios comparadores, esta el igual ==, el mayor > o menor <, y los mayor o igual >= y menor o igual <=

numero = float(input("\n\nescribi un numero:\n"))

if numero < 17:
    print("es menor que 17")
else:
    print("es mayor que 17")
    

# la diferencia entre el = y el == es que el = define una variable y le asigna un valor y el ==
# es un comparador que mira si las 2 variables son iguales o no y toma un valor de verdad

verdad = numero == nombre

print(verdad)

# existe la funcion exit() que funciona como en fortran

cierra = input("queres que finalice el programa?\n")

if cierra == "si":
    print("perfecto")
    exit()
else:
    propocito = input("que queres entonces?\n")

if propocito == "quiero ser feliz":
    print("vos podes")



