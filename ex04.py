################################################################
# Descrição: Calcula a área total de uma residência por cômodos#
# Parâmetros de entrada: Nome,largura e comprimento dos cômodos#
# Valores de saída:      Área individual e área total acumulada#
# Autor:                 Lucca Martinez Mendes                 #
################################################################

areaTotal = 0
continuar = "SIM"

while continuar.upper() != "NAO" and continuar.upper() != "NÃO":
    nome = input("Digite o nome do cômodo: ")
    largura = float(input(f"Digite a largura do {nome}(m): "))
    comprimento = float(input(f"Digite o comprimento do {nome}(m): "))
    
    areaComodo = largura * comprimento
    areaTotal += areaComodo
    
    print(f"Área do {nome}: {areaComodo:.2f}m²")
    continuar = input("Deseja continuar calculando novos cômodos? (SIM/NÃO): ").strip()

print(f"\nÁrea total acumulada da residência: {areaTotal:.2f}m²")
