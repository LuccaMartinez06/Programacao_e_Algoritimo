################################################################
# Descrição: Calcula a quantidade e percentual de números ímpares#
# Parâmetros de entrada: 10 valores inteiros para a matriz A   #
# Valores de saída:      Total de ímpares e percentual (%)     #
# Autor:                 Lucca Martinez Mendes                 #
################################################################

matriz_a = []

for i in range(10):
    val = int(input(f"Digite o elemento inteiro {i+1}: "))
    matriz_a.append(val)

impares = 0
for val in matriz_a:
    if val % 2 != 0:
        impares += 1

percentual = (impares / len(matriz_a)) * 100

print(f"\nTotal de elementos ímpares: {impares}")
print(f"Percentual de números ímpares: {percentual:.2f}%")[cite: 1, 2, 3]
