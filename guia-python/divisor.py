# Menor divisor de n maior que 1
n = 91
for d in range(2, n + 1):
    if n % d == 0:          # resto zero: d divide n
        print("menor divisor:", d)
        break               # sai da repetição
print("quociente:", n // d)
