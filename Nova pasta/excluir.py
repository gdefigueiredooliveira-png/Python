#Isso é um teste
produtos=['arroz','feijão','farinha','macarrão']
print('Produtos disponiveis')
i=0
for produto in produtos:
    print(i,"-",produto)
    i=i+1
    indice=int(input('Digite o número do produto que deseja excluir: '))
    if indice >=0 and indice <i:
        removido=produtos.pop(indice)
        print('Produto removido: ',removido)
    else:
        print('Índice inválido')
        print('lista atualizada: ',produtos)