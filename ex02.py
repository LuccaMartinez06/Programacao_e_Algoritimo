################################################################
# Descrição: Calcula a soma de grãos de trigo em um tabuleiro  #
#            de xadrez                                         #
# Parâmetros de entrada: Nenhum                                #
# Valores de saída:      Total de grãos de trigo em            #
#                        64 quadrados                          #
# Autor:                 Lucca Martinez Mendes                 #
################################################################

totalGraos = 0
graosQuadrado = 1

for x in range(1, 65):
    totalGraos += graosQuadrado
    graosQuadrado *= 2

print(f"O total de grãos de trigo no tabuleiro é: {totalGraos}")
