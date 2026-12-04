################################################################
# Descrição: Lê 20 temperaturas e calcula menor, maior e média #
# Parâmetros de entrada: 20 valores reais de temperatura       # 
# Valores de saída:      Menor, maior e média das temperaturas #
# Autor:                 Lucca Martinez Mendes                 #
################################################################

temperaturas = []

for i in range(20):
    temp = float(input(f"Digite a temperatura {i+1}/20 (°C): "))
    temperaturas.append(temp)

menor = min(temperaturas)
maior = max(temperaturas)
media = sum(temperaturas) / len(temperaturas)

print(f"\nMenor temperatura: {menor}°C")
print(f"Maior temperatura: {maior}°C")
print(f"Média das temperaturas: {media:.2f}°C")
