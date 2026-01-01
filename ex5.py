from ex4 import classificar_venda


def main():
    valores_vendas = [1200, 300, 800, 500]
    for valor in valores_vendas:
        print(f"Valor: {valor} → {classificar_venda(valor)}")


if __name__ == "__main__":
    main()
