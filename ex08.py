################################################################
# Descrição: Aplica regra de formação baseada no índice        #
# Parâmetros de entrada: 15 elementos reais para a matriz A    #
# Valores de saída:      Elementos resultantes da matriz B     #
# Autor:                 Lucca Martinez Mendes                 #
################################################################

matriz_a = []

for i in range(15):
    val = float(input(f"Digite o elemento real {i+1} da matriz A: "))
    matriz_a.append(val)

matriz_b = []
for i in range(len(matriz_a)):
    if i % 2 == 0:
        matriz_b.append(matriz_a[i] / 2)
    else:
        matriz_b.append(matriz_a[i] * 1.5)

print("\nElementos da Matriz B:", matriz_b)
