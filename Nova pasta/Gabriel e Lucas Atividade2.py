# #Primeira Atividade Avaliativa
usu='1234'
sn='1234'
nome=[]
endereco=[]
telefone=[]
cpf=[]
agencia=[]
conta=[]
saldo=[]
email=[]
data_nascimento=[]
tipo_conta=[]
senha=[]
limite=[]
indice=[nome,endereco,telefone,cpf,agencia,conta,email,data_nascimento,senha,tipo_conta,saldo,limite]
print('       Login')
usu_login=str(input('Nome de Usuário: '))
sn_login=str(input('Senha: '))
if usu==usu_login and sn==sn_login:
 print('Bem vindo!!')
 while True:
   print('       Menu')
   print('1-Cadastro de Cliente\n2-Consulta de Cadastro\n3-Exclusão de Cadastro\n4-Consulta do Saldo\n5-Depósito\n6-Saque\n7-Edição\n8-Sair')
   opcao=((input('Escolha uma Opção: ')))
   if opcao=='1':
        print('       Cadastro de Clientes')
        nome_cliente=input('Nome: ')
        senha_cliente=input('senha: ')
        telefone_cliente=input('Telefone: ')
        cpf_cliente=input('CPF: ')
        agencia_cliente=input('Agência: ')
        email_cliente=input('E_mail: ')
        data_nascimento_cliente=input('Data de Nascimento: ')
        tipo_conta_cliente=input('Tipo de Conta Corrente: ')
        endereco_cliente=input('Endereço: ')
        conta_cliente=input('Conta: ')
        while True:
         try:
          saldo_cliente=float(input('Saldo: '))
          break
         except:
          print('Digite Apenas Números no Saldo!!')
        while True:
            try:
              limite_cliente=float(input('Limite: '))
              nome.append(nome_cliente)
              senha.append(senha_cliente)
              telefone.append(telefone_cliente)
              cpf.append(cpf_cliente)
              agencia.append(agencia_cliente) 
              email.append(email_cliente)
              tipo_conta.append(tipo_conta_cliente)
              conta.append(conta_cliente)
              endereco.append(endereco_cliente)
              data_nascimento.append(data_nascimento_cliente)
              saldo.append(saldo_cliente)
              limite.append(limite_cliente)
              print ('Cliente Cadastrado!')
              break
            except:
              print('Digite Apenas Números!!')
   elif opcao=='2':
       print('       Consulta de Cadastro')
       cpf_digitado=input('Digite o CPF: ')
       if cpf_digitado in cpf:
          indice=cpf.index(cpf_digitado)
          print ('Nome: ',nome[indice])
          print('Endereço: ',endereco[indice])
          print('Telefone: ',telefone[indice])
          print('CPF: ',cpf[indice])
          print('Agência: ',agencia[indice])
          print('Tipo de Conta Corrente: ',tipo_conta[indice])
          print('E_mail: ',email[indice])
          print('Data de Nascimento: ',data_nascimento[indice])
          print('Senha: ',senha[indice])
          print('Conta: ',conta[indice])
       else:
           print('CPF não encontrado!!')
   elif opcao=='3':
       print('       Exclusão de Cadastro')
       cpf_digitado=input('Digite o CPF: ')
       if cpf_digitado in cpf:
        indice=cpf.index(cpf_digitado)
        nome.pop(indice)
        senha.pop(indice)
        telefone.pop(indice)
        cpf.pop(indice)
        agencia.pop(indice)
        email.pop(indice)
        tipo_conta.pop(indice)
        endereco.pop(indice)
        data_nascimento.pop(indice)
        conta.pop(indice)
        print(nome)
        print(senha)
        print(telefone)
        print(cpf)
        print(agencia)
        print(email)
        print(conta)
        print(endereco)
        print(data_nascimento)
        print(tipo_conta)
        print ('O Cadastro foi Excluído')
   elif opcao=='4':
      print('       Consulta de Saldo')
      conta_digitada=input('Digite o número da Conta: ')
      if conta_digitada in conta:
         indice=conta.index(conta_digitada)
         senha_digitada=input('Digite a senha: ')
         if senha_digitada in senha:
            print('Seu Saldo é: R$',saldo[indice])
         else:
          print('Senha Incorreta!!')
      else:
         print('Conta não encontrada!!')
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
      while True:
       print('       Edição')
       print('1-Nome\n2-Endereço\n3-Telefone\n4-CPF\n5-Agência\n6-E-mail\n7-Data de Nascimento\n8-Tipo de Conta\n9-Senha\n10-Limite de Crédito\n11-Sair da Edição')
       edicao=(input('Escolha uma opção para ser editada: '))
       if edicao=='1':
         conta_digitada=input('Digite a Conta: ')
         if conta_digitada in conta:
          indice=conta.index(conta_digitada)
          nome_alterado=input('Novo nome: ')
          nome[indice]=nome_alterado
          print(f'Nome Alterado: {nome[indice]}')
         else:
          print('Conta não encontrada!!')
       elif edicao=='2':
         conta_digitada=input('Digite a Conta: ')
         if conta_digitada in conta:
          indice=conta.index(conta_digitada)
          endereco_alterado=input('Novo Endereço: ')
          endereco[indice]=endereco_alterado
          print (f'Endereço Alterado: {endereco[indice]}')
         else:
          print('Conta não encontrada!!')
       elif edicao =='3':
          conta_digitada=input('Digite a Conta: ')
          if conta_digitada in conta:
           indice=conta.index(conta_digitada)
           telefone_alterado=input('Novo Telefone: ')
           telefone[indice]=telefone_alterado
           print (f'Telefone Alterado: {telefone[indice]}')
          else:
           print('Conta não encontrada!!')
       elif edicao =='4':
          conta_digitada=input('Digite a Conta: ')
          if conta_digitada in conta:
           indice=conta.index(conta_digitada)
           cpf_alterado=input('Novo CPF: ')
           cpf[indice]=cpf_alterado
           print (f'CPF Alterado: {cpf[indice]}')
          else:
           print('Conta não encontrada!!') 
       elif edicao=='5':
          conta_digitada=input('Digite a Conta: ')
          if conta_digitada in conta:
           indice=conta.index(conta_digitada)
           agencia_alterado=input('Nova Agência: ')
           agencia[indice]=agencia_alterado
           print (f'Agência Alterada: {agencia[indice]}')
          else:
           print('Conta não encontrada!!') 
       elif edicao=='6':
          conta_digitada=input('Digite a Conta: ')
          if conta_digitada in conta:
           indice=conta.index(conta_digitada)
           email_alterado=input('Novo E-mail: ')
           email[indice]=email_alterado
           print (f'Email Alterado: {email[indice]}')
          else:
           print('Conta não encontrada!!')
       elif edicao=='7':
          conta_digitada=input('Digite a Conta: ')
          if conta_digitada in conta:
           indice=conta.index(conta_digitada)
           data_nascimento_alterado=input('Nova Data de Nascimento: ')
           data_nascimento[indice]=data_nascimento_alterado
           print (f'Data de Nascimento Alterada: {data_nascimento[indice]}')
          else:
           print('Conta não encontrada!!')
       elif edicao=='8':
          conta_digitada=input('Digite a Conta: ')
          if conta_digitada in conta:
           indice=conta.index(conta_digitada)
           tipo_conta_alterado=input('Novo Tipo de Conta: ')
           tipo_conta[indice]=tipo_conta_alterado
           print (f'Tipo de Conta Alterado: {tipo_conta[indice]}')
          else:
           print('Conta não encontrada!!')
       elif edicao =='9':
          conta_digitada=input('Digite a Conta: ')
          if conta_digitada in conta:
           indice=conta.index(conta_digitada)
           senha_alterado=input('Nova Senha: ')
           senha[indice]=senha_alterado
           print (f'Senha Alterada: {senha[indice]}')
          else:
           print('Conta não encontrada!!')
       elif edicao=='10':
          conta_digitada=input('Digite a Conta: ')
          if conta_digitada in conta:
           indice=conta.index(conta_digitada)
           while True:
             try:
              limite_alterado=float(input('Novo Limite: '))
              limite[indice]=limite_alterado
              print (f'Limite Alterado: {limite[indice]}')
              break
             except:
               print('Apenas Números!!')
          else:
           print('Conta não encontrada!!')
       elif edicao=='11':
         print('Saindo da Edição...') 
         break 
       else:
         print('Essa Opção Não existe!!')  
       
   elif opcao=='8':
      print('Você Saiu!!')
      break
   else:
     print('Esta opção não existe!!')
else:
  print('Senha ou Nome de Usuário Incorreto!!')