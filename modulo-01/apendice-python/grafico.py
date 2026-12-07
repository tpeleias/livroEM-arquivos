# Gráfico de f(x) = x² - 2x - 3 em texto, para x de -2 a 4.
def f(x):
    return x * x - 2 * x - 3

xs = []                  # os valores de x, de 0,5 em 0,5
x = -2.0
while x <= 4:
    xs.append(x)
    x = x + 0.5
for y in range(5, -5, -1):          # uma linha para cada y inteiro
    linha = f"{y:3} "
    for x in xs:
        if round(f(x)) == y:
            linha = linha + " *"
        elif x == 0:
            linha = linha + " |"     # eixo y
        elif y == 0:
            linha = linha + " -"     # eixo x
        else:
            linha = linha + "  "
    print(linha)
print("    -2       0       2       4")
