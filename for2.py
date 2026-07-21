n=[]
for i in range(10):
    numero=float(input('Digite um Número: '))
    n.append(numero)
print('O maior número é: ',max(n))
print('O Menor número é: ',min(n))
print(f'Soma dos números: {sum(n)}')
print(f'Média dos números: {sum(n)/len(n)}')