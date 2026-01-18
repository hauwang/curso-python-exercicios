#crie um algoritmo que leia um número e mostre o seu dobro, triplo e raiz quadrada

n = int(input('Escolha um  número: '))
d = n * 2
t = n * 3
r = n ** (1/2)
print('Número {}:\nDobro: {}\nTriplo: {}\nRaiz Quadrada: {}'.format(n,d,t,r))
