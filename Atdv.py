nome=str(input("Nome do Produto: "))
qntd=float(input("Quantidade Comprada: "))
vlru=float(input("Valor Unitário do Produto: R$"))
desct=int(input("Desconto: "))
vlrs=qntd*vlru
vlrd=desct/100
dt=vlrd*vlrs
total=vlrs-dt
print ("\nO Produto é: ",nome)
print("O valor total é: R$",total)
