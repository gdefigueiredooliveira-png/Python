opcao=0
while opcao<=5:
    print('             Calculadora')
    print('1- Multiplicação\n2-Divisão\n3-Adição\n4-Subtração\n5-Sair')
    opcao=int(input('Escolha uma Opção: '))
    if opcao==1:
        print('         Multiplicação')
        n1=float(input('Primeiro Número: '))
        n2=float(input('Segundo Número: '))
        mult=n1*n2
        print(n1,'x',n2,'= ',mult)
    elif opcao==2:
        print('         Divisão')
        n1=float(input('Primeiro Número: '))
        n2=float(input('Segundo Número: '))
        div=n1/n2
        print (n1,'/',n2,'= ',div)
    elif opcao==3:
        print('         Adição')
        n1=float(input('Primeiro Número: '))
        n2=float(input('Segundo Número: '))
        ad=n1+n2
        print (n1,'+',n2,'= ',ad)
    elif opcao==4:
        print('         Subtração')
        n1=float(input('Primeiro Número: '))
        n2=float(input('Segundo Número: '))
        sub=n1-n2
        print (n1,'-',n2,'= ',sub)
    elif opcao==5:
        print ('Você Saiu')
        break
    else:
        print('Opção Inválida')