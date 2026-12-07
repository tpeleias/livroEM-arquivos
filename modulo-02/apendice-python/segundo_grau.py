# Zeros de ax² + bx + c pelo discriminante.
a, b, c = 2, -7, 3
if a == 0:
    print("a = 0: a equação não é do 2º grau")
else:
    delta = b * b - 4 * a * c
    print("discriminante:", delta)
    if delta > 0:
        r = delta ** 0.5              # raiz quadrada
        x1 = (-b - r) / (2 * a)
        x2 = (-b + r) / (2 * a)
        print("dois zeros reais:", x1, "e", x2)
    elif delta == 0:
        print("um zero real (duplo):", -b / (2 * a))
    else:
        print("nenhum zero real")
