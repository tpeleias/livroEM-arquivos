def area(base, altura):     # área do retângulo
    return base * altura

def maior(a, b):
    if a > b:
        return a
    return b

print(area(3, 5))
print(maior(7, 2), maior(-1, 4))
print(maior(area(2, 6), 10))
