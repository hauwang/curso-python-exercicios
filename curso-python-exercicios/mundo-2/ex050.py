#Desenvolva um programa que leia seis números inteiros e mostre a soma apenas daqueles que forem pares.Se o valor
#digitado for impar, desconsidere-o
soma = 0
cont = 0
for c in range(1,7):
    num = int(input('ESCOLHA UM NÚMERO: '))
    if num % 2 == 0:
        soma += num
        cont += 1
print(f'Dos números escolhidos:')
print(f'{cont} são pares.')
print(f'A soma deles é: {soma}.')
