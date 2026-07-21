print("           Loja")
p1=float(input("Produto 1: R$"))
p2=float(input("Produto 2: R$"))
p3=float(input("Produto 3: R$"))
p4=float(input("Produto 4: R$"))
p5=float(input("Produto 5: R$"))
print("           Formas de Pagamento")
soma=p1+p2+p3+p4+p5
v2=(soma*10/100)
vt = soma-v2
print("          À vista ")
print("Desconto: R$",v2)
print("Valor total: R$",vt)
c2=(soma*5/100)
ct=soma-c2
print("          Cartão ")
print("Desconto: R$",c2)
print("Valor total: R$",ct)
pt=soma
print("          Parcelado ")
print("Desconto: Sem Descontos")
print("Valor total: R$",pt)