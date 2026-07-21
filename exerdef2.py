def valorPagamento(valor_prestacao, dias_atraso):
    if dias_atraso == 0:
        return valor_prestacao
    else:
        multa = valor_prestacao * 0.03
        juros = valor_prestacao * 0.001 * dias_atraso
        return valor_prestacao + multa + juros


quantidade_prestacoes = 0
valor_total = 0

while True:
    while True:
        try:
         valor = float(input("Digite o valor da prestação (0 para encerrar): "))
         break
        except ValueError:
            print("Valor inválido. Digite um número.")
    if valor == 0:
        break
    elif valor < 0:
        print("Valor inválido. Digite um valor positivo ou 0 para encerrar.")
        continue
    while True:
        try:
         dias = int(input("Digite o número de dias em atraso: "))
         break
        except ValueError:
            print("Valor inválido. Digite um número inteiro.")
    valor_pago = valorPagamento(valor, dias)

    print(f"Valor a ser pago: R$ {valor_pago:.2f}")

    quantidade_prestacoes += 1
    valor_total += valor_pago

print("\n===== RELATÓRIO DO DIA =====")
print(f"Quantidade de prestações pagas: {quantidade_prestacoes}")
print(f"Valor total das prestações pagas: R$ {valor_total:.2f}")