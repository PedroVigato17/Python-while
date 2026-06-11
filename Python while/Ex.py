nome = (input("Digite seu nome: "))
saldo = float(input("Digite seu saldo: "))
saque = float(input("Quanto deseja sacar(Digite 0 para encerrar)? "))
contador = 0
quantidade_de_dinheiro_sacado = 0

while saldo != 0 and saque <= saldo:
    saldo_atual = saldo - saque
    print("Seu saldo atual é de", saldo_atual)
    saque = float(input("Quanto deseja sacar(Digite 0 para encerrar)? "))
    saldo = saldo_atual
    contador += 1
    quantidade_de_dinheiro_sacado = quantidade_de_dinheiro_sacado + saque

