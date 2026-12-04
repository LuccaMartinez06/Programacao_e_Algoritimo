################################################################
# Descrição: Calcula o quociente inteiro de uma divisão por laço#
# Parâmetros de entrada: Dividendo e divisor                   #
# Valores de saída:      Resultado inteiro da divisão          #
# Autor:                 Lucca Martinez Mendes                 #
################################################################

dividendo = int(input("Digite o dividendo: "))
divisor = int(input("Digite o divisor: "))

if divisor == 0:
    print("Erro: Não é possível dividir por zero.")
else:
    quociente = 0
    acumulado = divisor
    while acumulado <= dividendo:
        quociente += 1
        acumulado += divisor
        
    print(f"O quociente inteiro da divisão é: {quociente}")
