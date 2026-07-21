código_cidade=[]
nome_cidade=[]
nome_estado=[]
número_veículos=[]
número_acidentes_vítima=[]
número_acidentes=[]
condutor_embriagado=[]
indice=[código_cidade,nome_cidade,nome_estado,número_veículos,número_acidentes_vítima,número_acidentes,condutor_embriagado]
resultado=[]
cidades=int(input('Número de Cidades: '))
for i in range (cidades):
    cd=input('Código da Cidade: ')
    código_cidade.append(cd)
    nc=input('Nome da Cidade: ')
    nome_cidade.append(nc)
    ne=input('Nome do Estado: ')
    nome_estado.append(ne)
    nv=int(input('Número de Veículos de Passeio: '))
    número_veículos.append(nv)
    nav=int(input('Número de Acidentes com Vítimas: '))
    número_acidentes_vítima.append(nav)
    na=int(input('Número de Acidentes sem Vítimas: '))
    número_acidentes.append(na)
    ce=int(input('Números de Condutores Embriagados: '))
    condutor_embriagado.append(ce)
    print('-------------------------------------------------------')
soma=indice[4] + indice[5]
resultado.append(soma)
print('Maior números de Acidentes: ',sum(resultado))
indice=número_veículos
print(f'Média de Veículos de todas as cidades:{sum(indice)/cidades}')