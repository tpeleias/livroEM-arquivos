# y = sen x (.) e y = b·sen(c·x) (*), x de 0 a 2π.
import math
b = 2     # amplitude da nova senoide
c = 2     # o período da nova senoide é 2π/|c|
pontos = 41              # x de 0 a 2π, de π/20 em π/20
for k in range(6, -7, -1):  # y = 3; 2,5; ...; -3
    y = k / 2
    linha = f"{y:5.1f} "
    for j in range(pontos):
        x = j * math.pi / 20
        if round(2 * b * math.sin(c * x)) == k:
            linha = linha + "*"
        elif round(2 * math.sin(x)) == k:
            linha = linha + "."
        elif k == 0:
            linha = linha + "-"
        else:
            linha = linha + " "
    print(linha)
print("      0         π/2       π        3π/2      2π")
periodo = 2 * math.pi / abs(c)
print(f"amplitude: {abs(b)}  período: {periodo:.2f}")
