#Sistema Bancário Simples
nome=[]
saldo=[]
indice=[nome,saldo]
print('         +-------------------+')
print ('        |Cadastro do Cliente|')
print('         +-------------------+')
nm_cliente=input('Nome do Cliente: ')
while True:
  try:
     sl_cliente=float(input('Saldo Inicial: R$'))
     break
  except ValueError:
      print('Digite Apenas Números!! ')
nome.append(nm_cliente)
saldo.append(sl_cliente)
while True:
    while True:
       try:
         print('         +---------------------+')
         print('         |         MENU        |')
         print('         |---------------------|')
         print('         | 1- Depositar        |')
         print('         | 2- Sacar            |')
         print('         | 3- Consultar Saldo  |')
         print('         | 4- Encerrar Sistema |')
         print('         +---------------------+')
    
         opcao=int(input('Escolha uma Opção: '))
         if 1>opcao>4:
          print('         +-------------------+')
          print('         | Opção Inexistente |')
          print('         +-------------------+')
         break
       except ValueError:
          print('         +-------------------+')
          print('         | Opção Inexistente |')
          print('         +-------------------+')
      
    match opcao:
       case 1:
          print('         +-------------------+')
          print('         |      Depósito     |')
          print('         +-------------------+')
          nm_digitado=input('Nome do Cliente para realizar Depósito: ')
          if nm_digitado in nome:
             indice=nome.index(nm_digitado)
             while True:
                try: 
                 vlr_depósito=float(input('Valor a ser Depositado: R$'))
                 break
                except ValueError:
                   print('Só números podem ser Digitados!!!')
             saldo[indice]+=(vlr_depósito)
             print(f'Valor Depositado: R${vlr_depósito}')
          else:
             print('Cliente não Encontrado!!')
       case 2:
          print('         +-------------------+')
          print('         |       Saque       |')
          print('         +-------------------+')
          nm_digitado=input('Nome do Cliente para realizar Saque: ')
          if nm_digitado in nome:
             indice=nome.index(nm_digitado)
             while True:
                try: 
                 vlr_saque=float(input('Valor a ser Sacado: R$'))
                 break
                except ValueError:
                   print('Só números podem ser Digitados!!!')
             if vlr_saque>saldo[indice]:
                print('O Valor é Maior do que seu Saldo!!')
             else:
                saldo[indice]-=(vlr_saque)
                print(f'Valor Sacado: R${vlr_saque}')
          else:
             print('Cliente não Encontrado!!')
       case 3:
          print('         +-------------------+')
          print('         |  Consultar Saldo  |')
          print('         +-------------------+')
          nm_digitado=input('Nome do Cliente para Consultar Saldo: ')
          if nm_digitado in nome:
             indice=nome.index(nm_digitado)
             print(f'Saldo: R${saldo[indice]}')
          else:
             print('Cliente não Encontrado!!')
       case 4:
          print('         +-------------------+')
          print('         | Sistema Encerrado |')
          print('         +-------------------+')
          break