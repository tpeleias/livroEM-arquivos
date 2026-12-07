# Tabela de valores de f(x) = x² - 2x - 3, de -2 a 4.
def f(x):
    return x * x - 2 * x - 3

x = -2.0
passo = 0.5
print("   x    f(x)")
while x <= 4:
    print(f"{x:5.1f}  {f(x):6.2f}")
    x = x + passo
