def D(A, B, C):          # determinante do capítulo
    return (A[0] * (B[1] - C[1]) + B[0] * (C[1] - A[1])
            + C[0] * (A[1] - B[1]))

A = (1, 1)
B = (3, 2)
for C in [(7, 4), (6, 4), (-3, -1)]:
    d = D(A, B, C)
    if d == 0:
        print(C, "alinhado com A e B")
    elif d > 0:
        print(C, "anti-horário, área", d / 2)
    else:
        print(C, "horário, área", -d / 2)
