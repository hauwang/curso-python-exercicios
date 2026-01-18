#Crie um programa que pergunte a quantidade km percorridos por um carro alugado e a quantidade de dias que ele foi
#alugado. Calcule o preço a pagar sabendo que custa R$60 por dia e R$0,15 por km rodado.

dia = int(input('A quantidade de dias que o carro foi alugado: '))
km = float(input('Quantos KM percorridos: '))
resultadodia = dia * 60
resultadokm = km * 0.15
print('''O carro foi alugado por {} dias e teve {}km percorridos.
Preço por KM: R${:.2f}
Preço por dia: R${:.2f}
Total: R${:.2f}'''.format(dia,km,resultadokm,resultadodia, resultadokm + resultadodia))