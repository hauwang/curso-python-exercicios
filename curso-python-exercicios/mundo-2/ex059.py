menu = 0
while menu != 5:
    n1 = int(input('Esolha o primeiro valor: '))
    n2 = int(input('Esolha o segundo valor: '))
    while menu != 5:
        menu = int(input('[1] SOMAR\n[2] MULTIPLICAR \n[3] MAIOR\n[4] NOVOS NÚMEROS\n[5] SAIR DO PROGRAMA\nESCOLHA UMA OPÇÃO: '))
        if menu == 1:
            soma = n1 + n2
            print(f'A soma entre {n1} + {n2} = {soma}')
        elif menu == 2:
            multiplicar = n1 * n2
            print(f'A multiplicação de {n1} * {n2} = {multiplicar}')
        elif menu == 3:
            if n1 > n2:
                print(f'O número maior entre {n1} e {n2} é: {n1}')
            else:
                print(f'O número maior entre {n1} e {n2} é: {n2}')
        elif menu == 4:
            break
            continue
        elif menu == 5:
            print('Finalizando...')
            break
