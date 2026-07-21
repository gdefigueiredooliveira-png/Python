def reverso(n):
    return int(str(n)[::-1])
entrada = input('Digite um número inteiro: ')
numero = int(entrada)
resultado=reverso(numero)
print(f'O inverso de {numero} é {resultado}')