def classificar_venda(valor_total):
    if valor_total > 1000:
        return "Venda alta"
    if valor_total > 500:
        return "Venda média"
    return "Venda baixa"


def main():
    print(f"Valor: 1200 → {classificar_venda(1200)}")
    print(f"Valor: 700 → {classificar_venda(700)}")
    print(f"Valor: 200 → {classificar_venda(200)}")


if __name__ == "__main__":
    main()
