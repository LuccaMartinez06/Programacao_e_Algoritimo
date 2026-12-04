################################################################
# Descrição: Lê valores positivos e calcula soma e a média     #
# Parâmetros de entrada: Valores numéricos informados          #
#                        pelo usuário                          #
# Valores de saída:      Soma, média e total de valores        #
# Autor:                 Lucca Martinez Mendes                 #
################################################################

soma = 0
quantidade = 0

valor = float(input("Digite um valor positivo (negativo para encerrar): "))

while valor >= 0:
    soma += valor
    quantidade += 1
    valor = float(input("Digite um valor positivo (negativo para encerrar): "))

if quantidade > 0:
    media = soma / quantidade
    print(f"\nSoma: {soma}")
    print(f"Média: {media:.2f}")
    print(f"Total de valores lidos: {quantidade}")
else:
    print("\nNenhum valor positivo foi informado.")
