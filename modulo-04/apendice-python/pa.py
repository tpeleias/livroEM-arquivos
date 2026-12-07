# Termos de uma PA por recorrência e a soma.
a = 2           # primeiro termo
r = 7           # razão
soma = 0
print("n  termo  soma")
for n in range(1, 11):
    soma = soma + a
    print(f"{n:2} {a:6} {soma:5}")
    a = a + r
