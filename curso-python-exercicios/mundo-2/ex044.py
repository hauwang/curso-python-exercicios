produto = float(input('Qual o valor do produto?\nR$'))
pagamento = int(input('Qual a forma de pagamento?\n1 - À vista \n2 - Cartão \n3 - Cartão 2x \n4 - Cartão 3x ou mais\nEscolha: '))
if pagamento == 1:
    print(f'O valor do produto R${produto:.2f} à vista fica R${produto - (produto * 10 / 100):.2f}!')
elif pagamento == 2:
    print(f'O valor do produto R${produto:.2f} à vista no cartão fica R${produto - (produto * 5 / 100):.2f}!')
elif pagamento == 3:
    print(f'O valor do produto fica R${produto:.2f}')
else:
    print(f'O valor do produto R${produto:.2f} em 3X ou mais no cartão fica R${produto + (produto * 20/100):.2f}')

