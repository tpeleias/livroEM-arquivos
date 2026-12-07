from math import sqrt

TOL = 1e-9               # tolerância

def distancia(P, Q):
    return sqrt((Q[0] - P[0])**2 + (Q[1] - P[1])**2)

def reta_circ(a, b, c, C, r):    # reta ax + by + c = 0
    d = abs(a * C[0] + b * C[1] + c) / sqrt(a**2 + b**2)
    if abs(d - r) < TOL:
        return "tangente"
    if d < r:
        return "secante"
    return "exterior"

def duas_circ(C1, r1, C2, r2):   # com r1 >= r2
    d = distancia(C1, C2)
    if d < TOL:
        return "concêntricas"
    if abs(d - (r1 + r2)) < TOL:
        return "tangentes exteriores"
    if abs(d - (r1 - r2)) < TOL:
        return "tangentes interiores"
    if d > r1 + r2:
        return "exteriores"
    if d > r1 - r2:
        return "secantes"
    return "uma interior à outra"

print(reta_circ(1, 1, -1, (0, 0), 5))
print(reta_circ(1, -3, 10, (0, 0), sqrt(10)))
print(10 / sqrt(10), sqrt(10))
print(duas_circ((0, 0), 5, (6, 0), sqrt(13)))
print(duas_circ((3, 4), 3, (0, 0), 2))
