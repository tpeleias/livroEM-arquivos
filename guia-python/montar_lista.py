quadrados = []
for k in range(1, 6):
    quadrados.append(k ** 2)
print(quadrados)
print(9 in quadrados, 10 in quadrados)
dobros = [2 * q for q in quadrados]
print(dobros)
conta = [0] * 4         # quatro zeros
conta[2] = conta[2] + 1
print(conta)
copia = quadrados[:]    # cópia da lista
copia[0] = 100
print(quadrados[0], copia[0])
