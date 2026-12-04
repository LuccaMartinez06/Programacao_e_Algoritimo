################################################################
# Descrição: Valida matrizes A e B e gera a matriz C unida     #
# Parâmetros de entrada: Valores numéricos com validação interna#
# Valores de saída:      Elementos da matriz C (24 elementos)  #
# Autor:                 Lucca Martinez Mendes                 #
################################################################

matriz_a = []
print("--- Entrada da Matriz A (Divisíveis por 2 ou 3) ---")
while len(matriz_a) < 12:
    val = int(input(f"Digite o elemento {len(matriz_a)+1}: "))
    if val % 2 == 0 or val % 3 == 0:
        matriz_a.append(val)
    else:
        print("Valor inválido! Deve ser divisível por 2 ou 3.") 

matriz_b = []
print("\n--- Entrada da Matriz B (Não múltiplos de 5) ---")
while len(matriz_b) < 12:
    val = int(input(f"Digite o elemento {len(matriz_b)+1}: "))
    if val % 5 != 0:
        matriz_b.append(val)
    else:
        print("Valor inválido! Não pode ser múltiplo de 5.")

matriz_c = matriz_a + matriz_b
print("\nElementos da Matriz C (Junção):", matriz_c)
