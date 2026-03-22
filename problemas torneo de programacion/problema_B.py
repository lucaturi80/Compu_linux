


# funciones


def factorizar(n):  # funcion que devuelve una lista con los factores primos de n
    factores = []
    divisor = 2
    while n > 1:
        while n % divisor == 0:   # % devuelve el resto de la divicion entera
            factores.append(divisor)
            n //= divisor         # // devuelve la divicion de n/divisor redondeada hacia abajo
        divisor += 1              # el = le asigna directamente el resultado a la variavle n
    return factores



#programa

N = int(input("Introduzca el largo de la palabra,N: \n"))

if N < 2:
    print("N debe ser >= 2")
    exit()
elif N > 1000000:
    print("N debe ser menor que 10⁶")
    exit()

factores = factorizar(N)  #creo un a lista con los factores primos del numero N

print(factores)


factores_unicos = []

# creo una lista con los factores primos sin que se repitan
for i in factores:
    if i not in factores_unicos:
        factores_unicos.append(i)

multiplicidad = factores_unicos.copy() # creo una lista que dira cuantas veces aparece 
                                       # el factor en la lista origital de factores

print("1")
print(factores_unicos)
print(multiplicidad)

for i in range(len(multiplicidad)):     # hago que la lista multiplicidad muestre la cantidad
    multiplicidad[i] = 0                # de veces que aparece el factor en la lista original


for i in range(len(factores_unicos)):
    for n in range(len(factores)):
        if factores[n] == factores_unicos[i]:
            multiplicidad[i] += 1

print("2")
print(factores_unicos)
print(multiplicidad)

K = len(factores_unicos)
R = []

# creo la variable R que sera el periodo mas grande que puede tener con cada divisor primo
# si K = 1 le resto 1 ya que el periodo mas grande multiplo de factores primos seria el pro
# pio numero y si es mayor tengo que preguntar si tiene periodos de longitud igual a la mul
# tiplicidad de cada factor elevada a este, ya que tiene los periodos de multiplicidad
# menor en cuenta
if K == 1:
    R.append(factores_unicos[0] ** (multiplicidad[0] - 1))
else:
    for i in range(len(factores_unicos)):
        R.append(factores_unicos[i] ** multiplicidad[i])


#salida
print("Salida:")

print(K)
for n in range(len(factores_unicos)):
   print("1 " + str(R[n]))








