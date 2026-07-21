Nome_restaurante=[]
Cidade=[]
Estado=[]
Quantidade_funcionários=[] 
Quantidade_clientes_mês=[] 
Faturamento_mensal=[] 
Quantidade_pedidos_entregues=[]
Quantidade_pedidos_cancelados=[] 
Nota_média_0a10=[] 
Quantidade_cardápio=[] 
notas_9=[]
itens_100=[]
faturamento_100000=[]
nome=[]
nome_nota=[]
nome_faturamento=[]
faturamento_média=[]
indice=[Nome_restaurante,Cidade,Estado,Quantidade_funcionários,Quantidade_clientes_mês,Faturamento_mensal,Quantidade_pedidos_entregues,Quantidade_pedidos_cancelados,Nota_média_0a10,Quantidade_cardápio]
while True:
   print('       Menu')
   print('1-Cadastrar restaurantes\n2-Exibir Relatório Completo\n3-Buscar Restaurante pelo Nome\n4-Mostrar Estatísticas Gerais\n5-Atualizar Dados de Restaurante\n6-Remover Restaurante\n7-Sair do Sistema')
   opcao=(input('Escolha uma Opção: '))
   if opcao=='1':
     while True:
       try:
        qnt_restaurantes=int(input('Qual a quantidade de restaurantes: '))
        break
       except:
          print('Insira um Número Válido!!')
     for i in range (qnt_restaurantes):
        print('       Cadastro de Restaurantes')
        Nome_restaurante1=input('Nome: ')
        Cidade1=input('Cidade: ')
        Estado1=input('Estado: ')
        while True:
           try:
               Quantidade_funcionários1=int(input('Quantidade de Funcionários: '))
               break
           except ValueError:
               print('Por favor, insira um número válido.')
        while True:
           try:
               Quantidade_clientes_mês1=float(input('Quantidade de Clientes por Mês: '))
               break
           except ValueError:
               print('Por favor, insira um número válido.')
        while True:
           try:
               Faturamento_mensal1=float(input('Faturamento Mensal: R$'))
               break
           except ValueError:
               print('Por favor, insira um número válido.')
        while True:
           try:
               Quantidade_pedidos_entregues1=int(input('Quantidade de Pedidos Entregues: '))
               break
           except ValueError:
               print('Por favor, insira um número válido.')
        while True:
           try:
               Quantidade_pedidos_cancelados1=int(input('Quantidade de Pedidos Cancelados: '))
               break
           except ValueError:
               print('Por favor, insira um número válido.')
        while True:
           try:
               Nota_média_0a101=float(input('Nota Média (0 a 10): '))
               if 0 <= Nota_média_0a101 <= 10:
                   break
               else:
                   print('Por favor, insira um número entre 0 e 10.')
           except ValueError:
               print('Por favor, insira um número válido.')
        while True:
           try:
               Quantidade_cardápio1=int(input('Quantidade de Itens no Cardápio: '))
               break
           except ValueError:
               print('Por favor, insira um número válido.')
        Nome_restaurante.append(Nome_restaurante1)
        Cidade.append(Cidade1)
        Estado.append(Estado1)
        Quantidade_funcionários.append(Quantidade_funcionários1)
        Quantidade_clientes_mês.append(Quantidade_clientes_mês1)
        Faturamento_mensal.append(Faturamento_mensal1)
        if Faturamento_mensal1 >=100000:
           faturamento_100000.append(Faturamento_mensal1)
           nome_faturamento.append(Nome_restaurante1)
        Quantidade_pedidos_entregues.append(Quantidade_pedidos_entregues1)
        Quantidade_pedidos_cancelados.append(Quantidade_pedidos_cancelados1)
        Nota_média_0a10.append(Nota_média_0a101)
        if Nota_média_0a101 >=9:
           notas_9.append(Nota_média_0a101)
           nome_nota.append(Nome_restaurante1)
        Quantidade_cardápio.append(Quantidade_cardápio1)
        if Quantidade_cardápio1 >100:
           itens_100.append(Quantidade_cardápio1)
           nome.append(Nome_restaurante1)
        
        

        print ('Restaurante Cadastrado!')
   elif opcao=='2':
       print('       Relatório Completo')
       while True:
          try:
           print('\nRestaurantes com mais de 100 itens no cardápio:\nNome: ',nome,'\nQuantidade de Itens:',itens_100)
           break
          except ValueError:
             print('\nNão há Restaurantes com mais de 100 itens no Cardápio!!')
             break
       while True:
          try:
           print('\nRestaurantes com nota média acima de 9:\nNome: ',nome_nota,'\nNota: ',notas_9)
           break
          except ValueError:
             print('\nNão há Restaurantes com nota acima de 9!!')
             break
       while True:
          try:
           indice=Quantidade_clientes_mês.index(max(Quantidade_clientes_mês))   
           print('\nO Restaurante com maior número de clientes atendidos por mês:\nNome: ',Nome_restaurante[indice],'\nQuantidade de Clientes por Mês: ',Quantidade_clientes_mês[indice])
           break
          except ValueError:
             print('\nNão há Restaurante com maior quantidade de clientes por mês!!')
             break
       while True:
          try:
           print('\nRestaurantes com faturamento mensal acima de R$100.000:\nNome: ',nome_faturamento,'\nFaturamento: ',faturamento_100000)
           break
          except ValueError:
             print('\nNão há Restaurantes com Faturamento maior que R$100.000,00!!')
             
   elif opcao=='3':
       print('       Busca de Restaurante pelo Nome')
       nome_digitado=input('Digite o Nome do Restaurante: ')
       if nome_digitado in Nome_restaurante:
           indice=Nome_restaurante.index(nome_digitado)
           print(f'Nome: {Nome_restaurante[indice]}\nCidade: {Cidade[indice]}\nEstado: {Estado[indice]}')
       else:
           print('Restaurante não encontrado.')
   elif opcao=='4':
      print('       Mostrar Estatísticas Gerais')
      Média_geral=sum(Faturamento_mensal)/qnt_restaurantes
      if Faturamento_mensal1 > Média_geral:
         faturamento_média.append(Faturamento_mensal1)
      while True:
          try:
           indice=Faturamento_mensal.index(Faturamento_mensal1)
           print('\nRestaurantes que possuem Faturamento acima de Média Geral:\nNome: ',nome,'\nQuantidade de Itens:',itens_100)
           break
          except ValueError:
             print('\nNão há Restaurantes com mais de 100 itens no Cardápio!!')
             break
      while True:
          try:
           print('\nRestaurantes com nota média acima de 9:\nNome: ',nome_nota,'\nNota: ',notas_9)
           break
          except ValueError:
             print('\nNão há Restaurantes com nota acima de 9!!')
             break
      while True:
          try:
           indice=Quantidade_clientes_mês.index(max(Quantidade_clientes_mês))   
           print('\nO Restaurante com maior número de clientes atendidos por mês:\nNome: ',Nome_restaurante[indice],'\nQuantidade de Clientes por Mês: ',Quantidade_clientes_mês[indice])
           break
          except ValueError:
             print('\nNão há Restaurante com maior quantidade de clientes por mês!!')
             break
      while True:
          try:
           print('\nRestaurantes com faturamento mensal acima de R$100.000:\nNome: ',nome_faturamento,'\nFaturamento: ',faturamento_100000)
           break
          except ValueError:
             print('\nNão há Restaurantes com Faturamento maior que R$100.000,00!!')

   elif opcao=='5':
      print('       Depósito')
      conta_digitada=(input('Digite o número da Conta: '))
      if conta_digitada in conta:
         indice=conta.index(conta_digitada)
         while True:
            try:
             valor_depósito=float(input('Digite o Valor a ser Depósitado:R$'))
             saldo[indice]+=(valor_depósito)
             print (f'Saldo Atual:R${saldo[indice]} ')
             break
            except:
               print('Apenas Números!!')
      else:
         print('Conta não encontrada!!')
   elif opcao=='6':
      print('       Saque')
      conta_digitada=input('Digite o número da Conta: ')
      if conta_digitada in conta:
         indice=conta.index(conta_digitada)
         senha_digitada=input('Digite a senha: ')
         if senha_digitada in senha:
            print (f'Saldo Atual:R${saldo[indice]}')
            while True:
               try:
                valor_saque=float(input('Digite o Valor a ser Sacado:R$'))
                if valor_saque>saldo[indice]:
                 print('Saldo Insuficiente!!')
                else:
                 saldo[indice]-=valor_saque
                 print (f'Saldo Atual:R${saldo[indice]}')
                 break
               except:
                  print('Apenas Números!!')
         else:
            print('Senha Incorreta!!')
      else:
         print('Conta não encontrada!!')
   elif opcao=='7':
      print('Você Saiu!!')
      break
   else:
      print('Esta Opção não existe!!')