from fractions import Fraction

def divisores(n):        # divisores positivos de n
    lista = []
    for d in range(1, abs(n) + 1):
        if n % d == 0:
            lista.append(d)
    return lista

def valor(coef, x):      # Briot-Ruffini (Horner)
    r = 0
    for c in coef:
        r = r * x + c
    return r

P = [2, -3, -3, 2]       # 2x^3 - 3x^2 - 3x + 2
candidatas = []
for p in divisores(P[-1]):
    for q in divisores(P[0]):
        for s in [p, -p]:
            f = Fraction(s, q)
            if f not in candidatas:
                candidatas.append(f)
for f in candidatas:
    if valor(P, f) == 0:
        print(f, "raiz")
    else:
        print(f, "P =", valor(P, f))
