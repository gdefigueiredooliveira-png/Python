cd1=''
cd2=''
cd3=''
sn1=1234
opcao=0
clientes=[cd1,cd2,cd3]
while True:
    print('Bem vindo')
    print('1- Cadastro\n2- consulta\n3- Exclusão')
    opcao=int(input('Escolha uma Opção: '))
    if opcao==1:
     print('      Cadastro')
     cd1=str(input('Digite o Nome do Cliente: '))
     idade=int(input('Digite a Idade do Cliente: '))
     estadocivil=str(input('Digite o Estado Civil do Cliente: '))
     cargo=str(input('Digite o Cargo do Cliente: '))
     sn=int(input('Digite a sua senha de admin: '))
     if sn==sn1:
        print('Cadastro realizado com Sucesso!')
        print('Deseja cadastrar outro cliente? (s/n)')
        resposta = str(input())
        if resposta == 's':
           cd2=str(input('Digite o Nome do Cliente: '))
           idade=int(input('Digite a Idade do Cliente: '))
           estadocivil=str(input('Digite o Estado Civil do Cliente: '))
           cargo=str(input('Digite o Cargo do Cliente: '))
           sn=int(input('Digite a sua senha de admin: '))
        if sn==sn1:
            print('Cadastro realizado com Sucesso!')
            print('Deseja cadastrar outro cliente? (s/n)')
            resposta = str(input())
            if resposta == 's':
                 cd3=str(input('Digite o Nome do Cliente: '))
                 idade=int(input('Digite a Idade do Cliente: '))
                 estadocivil=str(input('Digite o Estado Civil do Cliente: '))
                 cargo=str(input('Digite o Cargo do Cliente: '))
                 sn=int(input('Digite a sua senha de admin: '))
            if sn==sn1:
                      print('Cadastro realizado com Sucesso!')
            else:
                      print('Senha Incorreta!')
        else:
            print('Voltando ao menu principal...')
     else:
        print('Senha Incorreta!')
    if opcao==2:
       print('      Consulta')
       visualizar=str(input('Digite o nome do cliente: '))
       index_cliente = next((index for index, cliente in enumerate(clientes) if cliente['nome'] == visualizar), None)
       if index_cliente is not None:
           cliente_encontrado = clientes[index_cliente]
           print(f"Nome: {cliente_encontrado['nome']}")
           print(f"Idade: {cliente_encontrado['idade']}")
           print(f"Estado Civil: {cliente_encontrado['estado_civil']}")
           print(f"Cargo: {cliente_encontrado['cargo']}")
       else:
           print('Cliente não encontrado.')
