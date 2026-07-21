#Sistema de Agência de Viagens
nome=[]
valor=[]
quantidade=[]
indice=[quantidade,valor,nome]
while True:
    while True:
       try:
         print('         +-------------------------+')
         print('         |         MENU            |')
         print('         |-------------------------|')
         print('         | 1- Cadastro             |')
         print('         | 2- Destinos Disponíveis |')
         print('         | 3- Comprar Passagem     |')
         print('         | 4- Consultar Vagas      |')
         print('         | 5- Encerrar Sistema     |')
         print('         +-------------------------+')
    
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
        print('         |Cadastro do Destino|')
        print('         +-------------------+')
        while True:
           try:
            qnt_dt=int(input('Quantos destinos você quer Cadastrar: '))
            break
           except ValueError:
            print('Digite apenas números!!')
        for i in range(qnt_dt):
            nm_destino=input('Nome do Destino: ')
            while True:
                try:
                    vlr_passagem=float(input('Valor da Passagem: R$'))
                    break
                except ValueError:
                    print('Digite Apenas Números!! ')
            while True:
                try:
                    quantidade_vagas=float(input('Quantidade de Vagas: '))
                    break
                except ValueError:
                    print('Digite Apenas Números!! ')
            nome.append(nm_destino)
            quantidade.append(quantidade_vagas)
            valor.append(vlr_passagem)
            print('Destino Cadastrado!!\n')
     case 2:
        print('         +--------------------+')
        print('         |Destinos Disponíveis|')
        print('         +--------------------+')
        for i in nome:
           print(i)
     case 3:
        print('         +--------------------+')
        print('         |  Comprar Passagem  |')
        print('         +--------------------+')
        nm_digitado=input('Nome do destino que você deseja Comprar a Passagem:')
        if nm_digitado in nome:
           indice=nome.index(nm_digitado)
           if quantidade[indice]<=0:
              print('Vagas Esgotadas!!')
           else:
            print(f'Valor da Passagem: R${valor[indice]}')
            while True:
               try:
                passagem=int(input('Deseja Comprar quantas Passagens: '))
                break
               except ValueError:
                  print('Apenas Números!!')
            if passagem <= 0:
               print('Voltando ao Menu')
            elif passagem > quantidade[indice]:
               print('Não há Vagas o Suficiente!!')
            else:
                total=passagem*valor[indice]
                print(f'Valor Total das Passagens: R${total}')
                print('         +-------------+',end='')
                print('         +-------------+')
                print('         |  Confirmar  |',end='')
                print('         |  Cancelar   |')
                print('         +-------------+',end='')
                print('         +-------------+\n')
                op=input('ESCOLHA: ')
                if op == 'Confirmar':
                    print('Pagamento Concluido')
                    quantidade[indice]-=passagem
                elif op == 'Cancelar':
                    print('Pagamento Cancelado')
                else:
                   print('Essa Opção não existe!!')
                   continue
        else:
           print(' Destino Não Encontrado!!')
     case 4:
          print('         +--------------------+')
          print('         |  Consulta de Vagas |')
          print('         +--------------------+')
          nm_digitado=input('Destino que deseja Consultar: ')
          if nm_digitado in nome:
             indice=nome.index(nm_digitado)
             if quantidade[indice] == 0:
                print(f'O Destino {nome[indice]} Não tem Nenhuma Vaga')
             else:
              print(f'O Destino {nome[indice]} tem {quantidade[indice]} Vagas!!') 
          else:
             print ('Destino Não Encontrado!!')
     case 5:
          print('         +-------------------+')
          print('         | Sistema Encerrado |')
          print('         +-------------------+')
          break