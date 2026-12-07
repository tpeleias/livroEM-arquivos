# Pirâmide de base quadrada: lado da base 1, altura 1
n = 10                         # número de fatias
while n <= 1280:
    h = 1 / n                  # espessura de cada fatia
    volume = 0
    for i in range(n):
        y = i * h              # altura da base da fatia
        lado = 1 - y           # lado nessa altura
        volume = volume + lado ** 2 * h
    print(n, "fatias:", volume)
    n = 2 * n
