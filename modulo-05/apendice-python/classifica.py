# Classifica um triângulo pelos lados, comparando o
# quadrado do maior lado com a soma dos outros dois.
lados = [8, 15, 17]
lados.sort()             # põe em ordem crescente
c, b, a = lados          # a é o maior lado
if a >= b + c:
    print("não existe triângulo com esses lados")
elif a**2 == b**2 + c**2:
    print("retângulo")
elif a**2 < b**2 + c**2:
    print("acutângulo")
else:
    print("obtusângulo")
