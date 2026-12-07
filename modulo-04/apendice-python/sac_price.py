# Tabelas de financiamento nos sistemas SAC e Price.
def tabela(sistema, valor, taxa, n):
    # valor em reais; taxa mensal decimal; n parcelas
    saldo = valor
    total_juros = 0
    if sistema == "SAC":
        amort = valor / n              # amortização fixa
    else:
        # parcela fixa:
        parcela = valor * taxa / (1 - (1 + taxa) ** (-n))
    print(sistema)
    print("mês  parcela    juros   amort.     saldo")
    for mes in range(1, n + 1):
        juros = saldo * taxa
        if sistema == "SAC":
            parcela = amort + juros
        else:
            amort = parcela - juros
        saldo = saldo - amort
        total_juros = total_juros + juros
        print(f"{mes:3}{parcela:9.2f}{juros:9.2f}",
              f"{amort:8.2f}{abs(saldo):10.2f}")
    print(f"total de juros: {total_juros:.2f}")
    print()

tabela("SAC", 12000, 0.02, 6)
tabela("Price", 12000, 0.02, 6)
