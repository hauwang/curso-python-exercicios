#desenvolva um programa que nem vaixa eletronico, lendo o valor a sacar considerando cedular de 50,20,10,1
valor = int(input('QUANTO VOCÊ VAI SACAR?\nR$'))
total = valor
ced = 50
totalced = 0
while True:
    if total >= ced:
        total -= ced
        totalced += 1
    else:
        if totalced > 0:
            print(f'Total de {totalced} cédula de R${ced}.')
        elif ced == 50:
            ced = 20
        elif ced == 20:
            ced = 10
        elif ced == 10:
            ced = 1
        elif ced == 1:
            break
        totalced = 0
