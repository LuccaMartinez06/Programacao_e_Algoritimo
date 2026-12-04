################################################################
# Descrição: Constrói vetor B com somatório baseado no vetor A #
# Parâmetros de entrada: 20 elementos inteiros para a matriz A #
# Valores de saída:      Elementos da matriz B                 #
# Autor:                 Lucca Martinez Mendes                 #
################################################################

matriz_a = []

for i in range(20):
    val = int(input(f"Digite o elemento {i+1}/20 da matriz A: "))
    matriz_a.append(val)

matriz_b = []
for val in matriz_a:
    soma = 0
    for j in range(1, val + 1):
        soma += j
    matriz_b.append(soma)

print("\nElementos da Matriz B:", matriz_b)
