def divide(a, b):           # quociente e resto
    return a // b, a % b

q, r = divide(17, 5)
print(q, r)

def distancia(P, Q):        # P e Q são pares (x, y)
    return ((Q[0] - P[0]) ** 2 + (Q[1] - P[1]) ** 2) ** 0.5

print(distancia((0, 0), (3, 4)))
print(distancia((1, 1), (4, 5)))
