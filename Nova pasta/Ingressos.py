#Sistema de Compra de Ingressos
# Realizar compra
# Exibir resumo da compra
# Mostrar valor total
# Permitir novas compras até o usuário encerrar
Nome=[]
valor_ingresso=[]
tipo_ingresso=[]
quantidade_ingressos=[]
indice=[Nome,valor_ingresso,tipo_ingresso,quantidade_ingressos]
while True:
    try:
        n=int(input('Quantas compras você deseja fazer: '))
        break
    except:
        print('Apenas Números!!')
cont=0
for i in range(n):
    cont+=1
    print('         +--------------+')
    print(f'         |  Compra {cont}    |')
    print('         +--------------+')
    nome=input('Nome: ')
    Nome.append(nome)
    while True:
        try:
            Ingresso=int(input('Qual o tipo de ingresso\n1- Pista\n2- VIP\n3- Camarote\nEscolha Uma dessas opções:'))
            break
        except:
            print('Apenas Números!!')
    match Ingresso:
        case 1:
            pista=50
            valor_ingresso.append(pista)    
            tipo_ingresso.append('Pista')
        case 2:
            vip=120
            valor_ingresso.append(vip)    
            tipo_ingresso.append('VIP')
        case 3:
            camarote=250
            valor_ingresso.append(camarote)    
            tipo_ingresso.append('Camarote')
    if 1<Ingresso>3:
            print ('Esta Opção não existe!!')
    while True:
        try:
            quantidade=int(input('Quantidade de Ingressos: '))
            break
        except:
            print('Apenas Números!!')
    quantidade_ingressos.append(quantidade)
    consulta=input('Confirme seu Nome: ')
    if consulta in Nome:
   
        indice=Nome.index(consulta)
        total=valor_ingresso[indice]*quantidade_ingressos[indice]
        print('         +-------------+',end='')
        print('         +-------------+')
        print('         |  Confirmar  |',end='')
        print('         |  Cancelar   |')
        print('         +-------------+',end='')
        print('         +-------------+\n')
        op=input('ESCOLHA: ')
        if op =='Confirmar':
            print('         +--------------------+')
            print('         |  Resumo da Compra  |')
            print('         +--------------------+')
            print(f'Nome: {Nome[indice]}')
            print(f'Tipo de Ingresso: {tipo_ingresso[indice]}\nValor do Ingresso por Unidade: {valor_ingresso[indice]}')
            print(f'Quantidade de Ingressos: {quantidade_ingressos[indice]}')
            print(f'Valor Total da Compra: {total}\n')
            print('Compra Finalizada!!\n')
        elif op =='Cancelar':
            print("Compra Cancelada!!!!!\n")
        else:
            print("Essa opção Não existe!!")
            continue
    else:
        print(f'O Nome {consulta} não existe!!')
print('Suas Compras Foram Finalizadas!!')