nome=str(input("Digite seu nome: "))
p1=float(input("Produto 1: R$"))
p2=float(input("Produto 2: R$"))
p3=float(input("Produto 3: R$"))
soma=p1+p2+p3
print("Total: R$",soma)
media=soma/3
print("Média: R$",media)
i1=(soma*12/100)
it=soma+i1
print("Valor total com 12","%","  de imposto: R$",it)
d1=(it*5/100)
dt=it-d1
print("Valor total com 5","%"," de desconto: R$",dt)
print("Relatório: ")
print("Nome do cliente:",nome)
print("Valor total: R$",dt)