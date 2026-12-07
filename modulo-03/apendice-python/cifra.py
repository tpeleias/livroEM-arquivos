# Cifra em duas etapas: multiplicar por 3 e somar 5,
# sempre ficando com o resto da divisão por 26.
def multiplica(n):         # etapa 1
    return (3 * n) % 26

def soma(n):               # etapa 2
    return (n + 5) % 26

def desfaz_soma(n):        # desfaz a etapa 2
    return (n - 5) % 26

def desfaz_multiplica(n):  # desfaz a etapa 1
    return (9 * n) % 26

alfabeto = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
mensagem = "MATEMATICA"
cifrada = ""
for letra in mensagem:
    n = alfabeto.index(letra)
    m = multiplica(n)
    cifrada = cifrada + alfabeto[soma(m)]
print("cifrada:", cifrada)
volta = ""
for letra in cifrada:
    n = alfabeto.index(letra)
    m = desfaz_soma(n)
    volta = volta + alfabeto[desfaz_multiplica(m)]
print("de volta:", volta)
