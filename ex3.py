taxa = 0.1

def calcular_com_taxa(valor: float):
    return valor+valor*taxa

def testar_scope(valor):
    taxa = 0.2
    return valor+valor*taxa

valor_original = 10
valor1 = calcular_com_taxa(valor_original)
valor2 = testar_scope(valor_original) 
print(f"Valor 1: {valor1}")
print(f"Valor 2: {valor2}")