entrada = input().split()
numeros = [int(x) for x in entrada]

menor = numeros[0]
maior = numeros[0]

soma = 0
quantidade = 0

for elemento in numeros:
    if elemento < menor:
        menor = elemento
    if elemento > maior:
        maior = elemento
    if elemento % 2 != 0:
        soma = soma + elemento
        quantidade = quantidade + 1

if quantidade > 0:
    media = soma / quantidade
else:
    media = 0