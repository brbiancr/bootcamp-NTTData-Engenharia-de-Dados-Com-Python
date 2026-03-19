EXTRATO = []
SAQUES = 0
LIMITE = 500
saldo = 0

def saque(valor):
    global saldo, SAQUES
    if valor > LIMITE:
        print("Valor de saque excede o limite de R$500,00.")
    elif valor > saldo:
        print("Saldo insuficiente para realizar o saque.")
    elif SAQUES >= 3:
        print("Limite de saques diários atingido (3 saques).")
    elif valor < 0:
        print("Valor inválido para saque.")
    else:
        saldo -= valor  
        print(f"Saque de R${valor:.2f} realizado com sucesso.")
        EXTRATO.append(f"Saque: R${valor:.2f}")
        SAQUES += 1

def depositar(valor):
    global saldo
    if(valor < 0): 
        print("Valor inválido para depósito.")
    else: 
        saldo += valor  
        print(f"Depósito de R${valor:.2f} realizado com sucesso.")
        EXTRATO.append(f"Depósito: R${valor:.2f}")

def visualizar_extrato():
    print("\n=== Extrato ===")
    if not EXTRATO:
        print("Não foram realizadas movimentações.")
    else:
        for item in EXTRATO:
            print(item)
    print(f"Saldo atual: R${saldo:.2f}")

if __name__ == "__main__":
    while True:
        print("\n=== Sistema Bancário ===")
        print("1. Sacar")
        print("2. Depositar")
        print("3. Visualizar Extrato")
        print("4. Sair")
        
        escolha = input("Escolha uma opção: ")
        
        if escolha == '1':
            valor = float(input("Digite o valor para saque: ")) 
            saque(valor)
        elif escolha == '2':
            valor = float(input("Digite o valor para depósito: "))
            depositar(valor)
        elif escolha == '3':
            visualizar_extrato()
        elif escolha == '4':
            print("Saindo do sistema. Obrigado por usar nossos serviços!")
            break
        else:
            print("Opção inválida. Por favor, tente novamente.")