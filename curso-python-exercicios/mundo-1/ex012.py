#Faça um algorítimo que leia o preço de um produto e mostre seu novo preço com 5% de desconto

print('MERCADINHO SR. ANDREWS')
n = float(input('Qual o valor do produto R$'))
print('Estamos com uma oferta de 5% de desconto no valor desse produto!')
a = n - (n/100*5)
print('O valor do produto com desconto é R${:.2f}!'.format(a))

