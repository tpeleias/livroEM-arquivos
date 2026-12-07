from math import sqrt, atan2, cos, sin

def mult(z, w):          # (a + bi)(c + di)
    a, b = z
    c, d = w
    return (a * c - b * d, a * d + b * c)

def potencia(z, n):      # n multiplicações sucessivas
    p = (1, 0)
    for k in range(n):
        p = mult(p, z)
    return p

z = (1, 1)               # 1 + i
print("sucessivas:", potencia(z, 10))

rho = sqrt(z[0]**2 + z[1]**2)        # módulo
theta = atan2(z[1], z[0])            # argumento
r = rho**10
print("De Moivre:", r * cos(10 * theta))
print("          ", r * sin(10 * theta))
