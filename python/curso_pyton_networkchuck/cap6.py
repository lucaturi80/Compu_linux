#python tambien tiene operadores logicos como or, and, not se pueden usar entre otras cosas para 
# armar sentencias logicas complejas en un if 

edad = int(input("cuantos años tenes?\n"))
color = input("de que color son tus ojos?\n")
genero = input("sos hombre o mujer?\n")

if edad == 21 and color == "marron" and genero == "hombre": # si se cumplen las 3 igualdades dice que soy luca
    print("sos luca")                                       
elif edad == 19 or (color == "marron" and not genero == "hombre"): # si se cumple la de la edad o las otras 2
    print("sos maxima")                             # dice que es maxima, en not genero se cumple si el genero es distinto de hombre
else:                                               # equibalente al comparadpr != 
    print("nos se quien sos")







