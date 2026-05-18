matriz = []

for i in range(10):
    linha = []
    for j in range(10):
        if i == j:
            linha.append(1)
        else:
            linha.append(0)
    matriz.append(linha)

for x in matriz:
    print(x)