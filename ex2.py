def main():
    valor_unitario = 2.0
    quantidade = 20
    total = calcula_total(valor_unitario,quantidade)
    print(total)


def calcula_total(valor_unitario, quantidade):
    return valor_unitario*quantidade


main()