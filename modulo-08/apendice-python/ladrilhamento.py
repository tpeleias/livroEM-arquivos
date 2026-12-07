# Quais polígonos regulares ladrilham o plano sozinhos?
for n in range(3, 13):          # n: número de lados
    angulo = 180 * (n - 2) / n  # ângulo interno (graus)
    if 360 % angulo == 0:
        k = int(360 / angulo)   # polígonos por vértice
        print(n, "lados,", angulo, "graus: ladrilha;", k)
    else:
        a = round(angulo, 2)
        print(n, "lados,", a, "graus: não ladrilha")
