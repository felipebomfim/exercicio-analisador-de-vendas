def calcular_faturamento_total(vendas):
    faturamento_total = 0
    for venda in vendas:
        faturamento_total += venda["valor"] * venda["quantidade"]
    return faturamento_total


def main():
    vendas = [
        {"valor": 100.0, "quantidade": 2},
        {"valor": 50.0, "quantidade": 4},
        {"valor": 200.0, "quantidade": 1},
    ]
    print(f"Faturamento total: {calcular_faturamento_total(vendas):.2f}")

if __name__=="__main__":
    main()