print('GERADOR DE PA')
print('-=' * 10)
n = int(input('Primeiro termo: '))
razao = int(input('Razão PA: '))
termo = n
cont = 1
total = 0
mais = 10
while mais != 0:
    total += mais
    while cont <= total:
        print(f'{termo} -> ', end='')
        termo += razao
        cont += 1
    print('PAUSA')
    mais = int(input('Mais: '))
print('FIM')
print(f'Total de {total} termos cadastrados.')
