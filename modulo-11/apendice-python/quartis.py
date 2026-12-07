tempos = [4, 13, 2, 6, 3, 1, 7, 4, 2, 5, 3]  # em horas

# Ordenação por seleção
x = tempos[:]                  # cópia da lista
n = len(x)
comparacoes = 0
for i in range(n - 1):
    m = i                  # posição do menor
    for j in range(i + 1, n):
        comparacoes = comparacoes + 1
        if x[j] < x[m]:
            m = j
    x[i], x[m] = x[m], x[i]    # troca os dois de lugar
print(x)
print("comparações:", comparacoes)

def mediana(v):                # v já em ordem crescente
    k = len(v) // 2
    if len(v) % 2 == 1:
        return v[k]
    return (v[k - 1] + v[k]) / 2

metade = n // 2
print("Q1:", mediana(x[:metade]))
print("Q2:", mediana(x))
print("Q3:", mediana(x[n - metade:]))
