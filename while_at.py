n= int(input('Digite um Número: '))
soma=0
quant=0
while n!=0:
    soma+=n
    quant+=1
    print('Valor atual da soma: ',soma,'Quantidade: ',quant)
    n= int(input('Digite um Número: '))

media=soma/quant
print('Média: ',media)
    
