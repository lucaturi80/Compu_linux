numeros = list(range(1,10000))  # crea lista con los numeros entre 1 y 10000

#print(numeros)

# definimos una funcion que agarre un numero y mire el resto de dividir este numero por todos los que 
# estan entre 1 y el numero, si es divisible por alguno entonces devuelve el valor False, sino el True

# la sintaxis def sirve para definir funciones, donde segun el input, que esta en () al lado del nombre
# de la funcion, devuelve distintos valores con el return

# el for es como los loops de fortran, va cambiando la x desde el valor inicial hasta el final y hace
# las operaciones que tiene entre medio

# el % nos devuelve el resto de dividir numero por x

def es_primo(numero):          
    for x in range(2,numero):
        if (numero%x) == 0:
            return False
    return True

# ahora usamos la funcion filter que mira una lista y usa una funcion que devuelve valores de verdad
# para dejarlos o sacarlos, si funcion(numero[x]) = True entonces deja numero[x] en la lista

primos = list(filter(es_primo,numeros))

print(primos)


####################################################

def tre(num):
    if num == 3:
        return True
    else:
        return False
    
tres = list(filter(tre,numeros))

#print(tres)





