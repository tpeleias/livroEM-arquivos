from math import sqrt

def distancia(P, Q):
    return sqrt((Q[0] - P[0])**2 + (Q[1] - P[1])**2)

# estações de bicicleta; coordenadas em quilômetros
estacoes = [(0, 0), (4, 1), (1, 3),
            (5, 4), (2, 6), (7, 2)]
n = len(estacoes)
menor = 1000             # maior que qualquer distância
pares = 0
for i in range(n):
    for j in range(i + 1, n):
        pares = pares + 1
        d = distancia(estacoes[i], estacoes[j])
        if d < menor:
            menor = d
            par = (estacoes[i], estacoes[j])
print("pares comparados:", pares)
print("mais próximas:", par)
print("distância:", round(menor, 2), "km")
