# las variables pueden ser distintas clases de cantidad

nombre = "luca"  # cadenas de caracteres

edad = 21   # numeros enteros

edad_real = 21.54  # numero real

# la funcion type() nos dice el clase de cantidad que es una variable

print(type(nombre))
print(type(edad))
print(type(edad_real))

# con pyton podemos hacer operaciones con los simbolos comunes

mat = 7 ** 2 * 3 + 5 / 2 - 9 # - y +, * multiplicar y / dividir, ** potenciar

# y podemos sumar variables

jamon = mat + edad_real + edad

print(jamon)

# exiten funciones que le cambian la clase a una variable para poder sumar un input, que se guarda como cadena
# o para poder concatenar un numero en un print

print(type(jamon))

jamon = str(jamon)  # para cambiar a cadena de caracteres

print(type(jamon))

jamon = float(jamon)   # para cambiar a numero real

print(type(jamon))

jamon = int(jamon)   # para cambiar a numero entero

print(type(jamon))  # si combertimos un real a entero le corta los digitos decimales
print(jamon)  
print()
print()


numero = input("introduzca un numero y se le sumara 23")
numero = float(numero) + 23
print("el resultado es: " + str(numero))






