# Imposto de Renda mensal pela tabela progressiva
# (faixas arredondadas do Capítulo 3, Seção 2).
renda = 3400
if renda <= 2400:
    imposto = 0
elif renda <= 2800:
    imposto = 0.075 * renda - 180
elif renda <= 3750:
    imposto = 0.15 * renda - 390
elif renda <= 4650:
    imposto = 0.225 * renda - 671.25
else:
    imposto = 0.275 * renda - 903.75
print("imposto: R$", round(imposto, 2))
efetiva = 100 * imposto / renda       # em %
print("alíquota efetiva:", round(efetiva, 1), "%")
