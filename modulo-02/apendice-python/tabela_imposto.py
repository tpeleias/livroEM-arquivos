# Imposto e quanto sobra, para várias rendas.
print(" renda  imposto    sobra")
for renda in range(2000, 6001, 500):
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
    sobra = renda - imposto
    print(f"{renda:6} {imposto:8.2f} {sobra:8.2f}")
