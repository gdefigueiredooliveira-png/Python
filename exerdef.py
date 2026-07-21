def soma(x,y,z):
    result=x+y
    return result
while True:
    try:
        a=int(input('Primeiro Número: '))
        break
    except:
        print('Apenas Números!!!')
while True:
    try:
        b=int(input('Segundo Número: '))
        break
    except:
        print('Apenas Números!!!')
while True:
    try:
        c=int(input('Terceiro Número: '))
        break
    except:
        print('Apenas Números!!!')
res=soma(a,b,c) #Atribua a uma variável
print('Soma: ',res)