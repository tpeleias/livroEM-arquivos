# Todos os pares (i, j) com 1 ≤ i < j ≤ 4
pares = 0
for i in range(1, 5):
    for j in range(i + 1, 5):
        print(i, j)
        pares = pares + 1
print(pares, "pares")
