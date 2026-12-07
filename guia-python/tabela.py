# Juros simples: R$ 1000 a 2% ao mês
print("mês   juros  montante")
for mes in range(1, 5):
    juros = 1000 * 0.02 * mes
    print(f"{mes:3}{juros:8.2f}{1000 + juros:10.2f}")
x = 2 / 3
print(f"{x}  {x:.3f}  {x:g}")
