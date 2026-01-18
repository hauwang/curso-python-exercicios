print('GERADOR DE PA')
print('-=' * 10)
n = int(input('Primeiro termo: '))
razao = int(input('Razão PA: '))
termo = n
cont = 1
while cont <= 10:
    print(f'{termo} -> ', end='')
    termo += razao
    cont += 1
print('FIM')
