total = 0
maisdemil = 0
maisbarato = None
nomemaisbarato = ' '

while True:
    print('-' * 24)
    nome = input('QUAL O NOME DO PRODUTO?\nDIGITE: ').strip().upper()
    preço = float(input('QUAL O PREÇO DO PRODUTO?\nR$'))
    print('-' * 24)
    total += preço

    if preço > 1000:
        maisdemil += 1
    elif maisbarato is None or maisbarato > preço:
        maisbarato = preço
        nomemaisbarato = nome

    continuar = ' '
    while continuar not in ('S/N'):
        continuar = input('CONTINUAR?').strip().upper()
    if continuar == 'N':
        break
print('*'*50)
print(f'''O TOTAL DE GASTOS FOI R${total:.2f}
QUANTIDADE DE PRODUTO QUE CUSTA MAIS DE R$1000: {maisdemil}
O NOME DO PRODUTO MAIS BARATO É: {nomemaisbarato}''')
print('*'*50)


