# las tuplas son como listas pero que no se pueden cambiar

lista = [1,2,3,4.5,"mati"]

tupla = ("jamon","queso",17,34.5)

print(lista)
print(tupla)

lista[2] = 54

#tupla[1] = "ricota" # da error

print(lista)

#que no se puedan cambiar las hace mas rapida y ocupan menos memoria

import timeit

# test de velocidad lista

print(timeit.timeit(stmt='["enero","febrero","marzo","abril"]', number=10000000))

# test para las tuplas

print(timeit.timeit(stmt='("enero","febrero","marzo","abril")', number=10000000))

# tambien podemos definir varias variables a la vez<assssss

persona = ("luca","hombre",21,176.8)

(nombre,genero,edad,altura) = persona

print(nombre)
print(edad)







