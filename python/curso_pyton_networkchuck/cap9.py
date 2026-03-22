
# tambien podemos eliminar elementos de las listas con el metodo remove

lista = [1,2,3,4,5,6,7,8,9,10]

print(lista)

lista.remove(2)  # solo podemos eliminar de a 1 elemento con remove

print(lista)

# podemos eliminar todos los elementos con .clear()

lista.clear()

print(lista)

# tambien podemos eliminar elementos por indice con .pop

lista = ["sandia","uva","pera"]  # uva es el elemento 1

print(lista)

lista.pop(1)

print(lista)

# el .pop puede guarda la variavle eliminada en otra variable

fruta = lista.pop(1)

print(fruta)
print(lista)







