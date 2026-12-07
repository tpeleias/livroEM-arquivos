# O computador descobre um número de 1 a 1000
# com perguntas do tipo "é maior que...?".
segredo = 737
menor = 1
maior = 1000
perguntas = 0
while menor < maior:
    meio = (menor + maior) // 2
    perguntas = perguntas + 1
    if segredo > meio:
        print(f"É maior que {meio}? sim")
        menor = meio + 1
    else:
        print(f"É maior que {meio}? não")
        maior = meio
print("O número é", menor)
print("perguntas:", perguntas)
