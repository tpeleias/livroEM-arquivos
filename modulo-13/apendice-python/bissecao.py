def valor(coef, x):      # Briot-Ruffini (Horner)
    r = 0
    for c in coef:
        r = r * x + c
    return r

P = [1, 0, 1, -1]        # x^3 + x - 1
a, b = 0, 1              # P(a) < 0 < P(b)
tol = 0.001
passos = 0
while b - a >= tol:
    m = (a + b) / 2
    passos = passos + 1
    print(passos, m, round(valor(P, m), 4))
    if valor(P, m) == 0:
        break
    if valor(P, m) * valor(P, a) > 0:
        a = m
    else:
        b = m
print("a raiz está entre", a, "e", b)
