
#podemos agregar elementos a las listas con el metodo append que se pone despues de la variable con un punto

lista = ["sandia","uva","pera"]

print(lista)

lista.append("arandano") # solo puede agregar de 1 a la vez

print(lista)

# tambien podemos usar el metodo extend para combinar listas

lista.extend(["durazno","frutilla","melon"])

print(lista)

# o podemos combinar listas sumandolas

lista = lista + ["manzana","banana"]

print(lista)

#  para poner datos en el lugar que queramos de la lista podemos usar el metodo insert

lista.insert(4,"mango")  # solo podemos insertar de a 1 elemento

print(lista)



