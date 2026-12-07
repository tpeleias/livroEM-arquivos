from math import sqrt

# Polígono regular inscrito num círculo de raio 1
n = 6       # número de lados: começa no hexágono
s = 1       # lado do hexágono: igual ao raio
anterior = 0
pi = n * s / 2          # metade do perímetro
while pi - anterior > 0.0001:
    print(n, "lados:", pi)
    m = s / 2                    # metade do lado
    a = sqrt(1 - m ** 2)         # apótema (Pitágoras)
    s = sqrt(m ** 2 + (1 - a) ** 2)   # lado novo
    n = 2 * n
    anterior = pi
    pi = n * s / 2
print(n, "lados:", pi)
