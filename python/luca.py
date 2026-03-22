class luca():
    def __init__(self, provincia):
        self.ciudad = provincia
    def admitilo(self):
        if self.ciudad == "ushuaia":
            print("es verdad,.., me comi un pinguino")
        else:
            print("que hablas gil")
L = {}
ciudades = ["ushuaia", "chaco", "la rioja", "chepes" , "san luis", "villa maria"]
for ciudad in ciudades:
    L[ciudad] = luca(ciudad)

while(True):
    ciudad = input("luca de donde?")
    print(f"luca de {ciudad} admitilo")
    if ciudad in ciudades:
        L[ciudad].admitilo()
    elif ciudad == "nada nada":
        print("aaaah ves")
    elif ciudad == "chuquis":
        print("donde pingo es eso????")
    else:
        print(" a quien le hablas gil, ningun luca es de ahi")






