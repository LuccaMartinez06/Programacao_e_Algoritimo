################################################################
# Descrição: Mostrar as potências da base 3 de 0 a 15          #
# Parâmetros de entrada: Nenhum                                #
# Valores de saída:      Valores das potências de 3 (de 0 a 15)#
# Autor:                 Lucca Martinez Mendes                 #
################################################################

base = 3
potencia = 1

for x in range(16):
    print(f"3^{x} = {potencia}")
    potencia *= base
