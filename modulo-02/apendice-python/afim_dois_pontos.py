# Função afim f(x) = ax + b que passa por dois pontos.
x1, y1 = 20, 68     # 20 °C correspondem a 68 °F
x2, y2 = 50, 122    # 50 °C correspondem a 122 °F
if x1 == x2:
    print("entrada inválida: x1 e x2 são iguais")
else:
    a = (y2 - y1) / (x2 - x1)     # taxa de variação
    b = y1 - a * x1               # valor inicial
    print("a =", a, "e b =", b)
    if b == 0:
        print("y é proporcional a x")
    else:
        print("afim, mas não proporcional")
