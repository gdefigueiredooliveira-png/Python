nt= int(input('Nota: '))
soma=0
av=0
while nt!=0:
    soma+=nt
    av+=1
    nt= int(input('Nota: '))

media=soma/av
print('Avaliaçãoes: ',av)
print('Soma: ',soma)
print(f'Média: {media:.2f}')
    