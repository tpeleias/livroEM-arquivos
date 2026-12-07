# Todos os ternos com lados inteiros até 20,
# testando todas as possibilidades.
for a in range(1, 21):
    for b in range(1, a):
        for c in range(1, b):
            if b**2 + c**2 == a**2:
                print(c, b, a)
