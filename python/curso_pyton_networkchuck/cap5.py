# tambien se pueden poner un if adentro de otro if

nombre = input("cual es tu nombre?\n")

if nombre == "marco":
    que = float(input("decime un numero"))
    if que >= 17:
        print("ese numero es mayor o igual a 17")
    else:
        print("ese numero es menor que 17")
elif nombre == "maxima" or nombre == "mati" or nombre == "max" or nombre == "matita":
    print("ah, sos muy bonita vos, parece que hay alguien que te quiere un monton y te ama mucho")
    
else:
    print("que haces " + nombre + " todo piola?")
    
# tambien se puede poner el condicional elif luego de un if para que haga otra comparacion si la primera es falsa

orden = input("que queres para toamr?\n")

if orden == "te negro":
    precio = 200
elif orden == "te de frutos rojos":
    precio = 500
elif orden == "cafe":
    precio = 1000
elif orden == "vodka":
    precio = 1500
else:
    print("disculpa, no tenemos " + orden + " en este momento")
    exit()
    
n = int(input("y cuantos vas a querer?\n"))

precio = precio * n

print("El total seria: $" + str(precio))



