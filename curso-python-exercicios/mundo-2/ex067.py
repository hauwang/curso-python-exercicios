while True:
    print('=-'*10)
    num = int(input('Quer ver a tabuada? '))
    print('=-' * 10)
    if num < 0:
        break
    else:
        for c in range(1, 11):
            print(f'{num} x {c} = {num * c}')
    print('=-' * 10)
print('FIM')
