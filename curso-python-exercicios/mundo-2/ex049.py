#Refaça o DESAFIO 009, msotrando a tabuada de um número que o usuário escolher, só que utilizando
# o laço for
print('-'*10)
num = int(input('ESCOLHA UM NÚMERO PARA IDENTIFICAR SUA TABUADA: '))
print('-'*10)
print(f'A tabuada de {num} é:\n')
for tabuada in range(1,11):
    multiplicacao = num * tabuada
    print(f'{num} x {tabuada:2}: {multiplicacao}')
