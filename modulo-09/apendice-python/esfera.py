from math import pi

# Esfera de raio 1 = duas semiesferas
n = 10                         # fatias em cada semiesfera
while n <= 1280:
    h = 1 / n                  # espessura de cada fatia
    volume = 0
    for i in range(n):
        d = i * h              # distância ao centro
        r2 = 1 - d ** 2        # quadrado do raio da fatia
        volume = volume + pi * r2 * h
    print(n, "fatias:", 2 * volume)
    n = 2 * n
print("4/3 de pi:", 4 / 3 * pi)
