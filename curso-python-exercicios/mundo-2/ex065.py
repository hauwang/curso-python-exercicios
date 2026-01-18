continuar = 'S'
quantidade = soma = media = total = maior = menor = 0
while continuar in 'Ss':
    numeros = int(input('Digite um valor: '))
    total = numeros + total
    quantidade = quantidade + 1
    soma = numeros + soma
    if quantidade == 1:
        maior = menor = numeros
    else:
        if numeros > maior:
            maior = numeros
        elif numeros < menor:
            menor = numeros
    media = soma / quantidade
    continuar = str(input('Quer continuar? [S/N] ')).strip().upper()
print(f'A média dos números digitados são {media}')
print(f'O maior valor digitado foi {maior} e o menor foi {menor}')
