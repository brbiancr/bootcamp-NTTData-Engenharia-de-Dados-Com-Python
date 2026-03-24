import pytz
from datetime import datetime

def saque(*, valor, saldo, limite, saques, limite_saques, extrato):
    if valor > limite:
        print(f"Valor de saque excede o limite de R${limite:.2f}.")
    elif valor > saldo:
        print("Saldo insuficiente para realizar o saque.")
    elif saques >= limite_saques:
        print(f"Limite de saques diários atingido ({limite_saques} saques).")
    elif valor < 0:
        print("Valor inválido para saque.")
    else:
        saldo -= valor  
        print(f"Saque de R${valor:.2f} realizado com sucesso.")
        data_hora = datetime.now(pytz.timezone('UTC')).strftime('%d/%m/%Y %H:%M:%S')
        extrato.append(f"Saque: R$ {valor:.2f} | Data: {data_hora}")
        saques += 1
    return saldo, saques

def depositar(valor, saldo, extrato):
    if(valor < 0): 
        print("Valor inválido para depósito.")
    else: 
        saldo += valor  
        print(f"Depósito de R${valor:.2f} realizado com sucesso.")
        data_hora = datetime.now(pytz.timezone('UTC')).strftime('%d/%m/%Y %H:%M:%S')
        extrato.append(f"Depósito: R$ {valor:.2f} | Data: {data_hora}")
    return saldo

def visualizar_extrato(extrato, *, saldo):
    print("\n=== Extrato ===")
    if not extrato:
        print("Não foram realizadas movimentações.")
    else:
        for item in extrato:
            print(item)
    print(f"Saldo atual: R${saldo:.2f}")

def criar_usuario(usuarios):
    cpf = input("Digite o CPF (somente números): ")

    if filtrar_usuario(usuarios, cpf):
        print("ERRO! USUÁRIO JÁ CADASTRADO.")
        return
    
    nome = input("Digite o nome do usuário: ")
    data_nascimento = input("Digite a data de nascimento (DD/MM/AAAA): ")
    endereco = input("Digite o endereço (logradouro, número - bairro - cidade/sigla estado): ")
    usuarios.append({"nome": nome, "data_nascimento": data_nascimento, "cpf": cpf, "endereco": endereco})

    print("Usuário criado com sucesso!")

def filtrar_usuario(usuarios, cpf):
    for usuario in usuarios:
        if usuario["cpf"] == cpf:
            return usuario
    return False

def criar_conta(contas, conta):
    cpf = input("Digite o CPF do usuário para vincular à conta: ")
    usuario = filtrar_usuario(usuarios, cpf)

    if usuario is False:
        print("ERRO! USUÁRIO NÃO ENCONTRADO. POR FAVOR, CRIE O USUÁRIO ANTES DE CRIAR A CONTA.")
        return
    else:
        agencia = input("Digite o número da agência: ")
        conta += 1
        contas.append({"agencia": agencia, "numero_conta": conta, "usuario": usuario})
        print(f"Conta criada com sucesso! Número da conta: {conta}")
    return conta

def listar_contas(contas, usuarios):
    if not contas:
        print("Nenhuma conta cadastrada.")
    else:
        for conta in contas:
            print(f"Agência: {conta['agencia']} | Número da Conta: {conta['numero_conta']} | Titular: {conta['usuario']['nome']} (CPF: {conta['usuario']['cpf']})")
    

def menu():
    print("\n=== Sistema Bancário ===")
    print("1. Sacar")
    print("2. Depositar")
    print("3. Visualizar Extrato")
    print("4. Criar usuário")
    print("5. Criar conta")
    print("6. Listar contas e usuários")
    print("7. Sair")

if __name__ == "__main__":
    saldo = 0
    saques = 0
    limite_saques = 3
    extrato = []
    limite = 500
    usuarios = []
    contas = []
    conta = 0

    while True:
        menu()
        
        escolha = input("Escolha uma opção: ")
        
        if escolha == '1':
            valor = float(input("Digite o valor para saque: ")) 
            saldo, saques = saque(valor=valor, saldo=saldo, limite=limite, saques=saques, limite_saques=limite_saques, extrato=extrato)
        elif escolha == '2':
            valor = float(input("Digite o valor para depósito: "))
            saldo = depositar(valor, saldo, extrato)
        elif escolha == '3':    
            visualizar_extrato(extrato, saldo=saldo)
        elif escolha == '4':
            criar_usuario(usuarios)
        elif escolha == '5':
            conta = criar_conta(contas, conta)
        elif escolha == '6':
            listar_contas(contas, usuarios)
        elif escolha == '7':
            print("Saindo do sistema. Obrigado por usar nossos serviços!")
            break
        else:
            print("Opção inválida. Por favor, tente novamente.")