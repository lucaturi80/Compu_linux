class matrizz():
    def __init__(self, matriz):
        self.matriz = matriz 


    def suma(self):
        sumaa= 0
        for i in range(0,len(self.matriz)):
            for j in range(0,len(self.matriz[i])):
                #print(f"sumando {self.matriz[i][j]}")
                sumaa = sumaa + self.matriz[i][j]
        return sumaa

matriz = [[1,2,3,8],
          [4,5,6,8],
          [7,8,9,8]]

matriz = matrizz(matriz)
print(matriz.suma())


