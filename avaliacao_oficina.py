import json
import os
from datetime import datetime

# DADOS DO SISTEMA

clientes = []
veiculos = []
servicos = []

# Tabela de serviços e preços
tabela_servicos = {
    1: {"descricao": "Troca de óleo", "valor": 180.00},
    2: {"descricao": "Alinhamento", "valor": 100.00},
    3: {"descricao": "Balanceamento", "valor": 80.00},
    4: {"descricao": "Revisão completa", "valor": 450.00},
    5: {"descricao": "Troca de pastilhas de freio", "valor": 250.00},
    6: {"descricao": "Diagnóstico eletrônico", "valor": 120.00}
}

# FUNÇÕES AUXILIARES

def ler_inteiro(mensagem):
    while True:
        try:
            return int(input(mensagem))
        except ValueError:
            print("Digite um número inteiro válido!")

def ler_texto(mensagem):
    while True:
        texto = input(mensagem).strip()

        if texto:
            return texto

        print("Campo obrigatorio.")

def gerar_codigo(lista):
    if len(lista) == 0:
        return 1

    return max(item["codigo"] for item in lista) + 1

def formatar_valor(valor):
    return f"R$ {valor:.2f}".replace(".",",")

# CADASTRO DE CLIENTES

def cadastrar_cliente():

    print("---- CADASTRO DE CLIENTE ----")
    nome = ler_texto("Nome completo:")
    cpf = ler_texto("CPF:")

# verificar CPF duplicado
for cliente in clientes:
    if cliente("cpf") == cpf:
        print("Erro. CPF ja cadastrado")
        return

codigo = gerar_codigo(clientes)

cliente = {
        "codigo": codigo,
        "nome": nome,
        "telefone": telefone,
        "cpf": cpf
    }

clientes.append(cliente)

print(f"Cliente cadastrado com sucesso! Código: {codigo}")

# CADASTRO DE VEÍCULOS

def cadastrar_veiculo():

    print("\n---- CADASTRO DE VEÍCULO ----")

    if len(clientes) == 0:
        print("Cadastre um cliente antes de cadastrar um veículo!")
        return

    print("\nClientes cadastrados:")

    for cliente in clientes:
        print(f'{cliente["codigo"]} - {cliente["nome"]}')

    codigo_cliente = ler_inteiro("Código do cliente: ") 

    cliente_encontrado = None

    for cliente in clientes:
        if cliente["codigo"] == codigo_cliente:
            cliente_encontrado = cliente
            break

    if cliente_encontrado is None:
        print("Cliente não encontrado!")
        return   
    
    marca = ler_texto("Marca: ")
    modelo = ler_texto("Modelo: ")

    ano = ler_inteiro("Ano de fabricação: ")

    ano_atual = datetime.now().year

    if ano < 1886 or ano > ano_atual:
        print("Ano de fabricação inválido!")
        return

    placa = ler_texto("Placa: ").upper().replace("-", "").replace(" ", "")

    for veiculo in veiculos:
        if veiculo["placa"] == placa:
            print("Erro: placa já cadastrada!")
            return

    codigo = gerar_codigo(veiculos)

    veiculo = {
        "codigo": codigo,
        "codigo_cliente": codigo_cliente,
        "marca": marca,
        "modelo": modelo,
        "ano": ano,
        "placa": placa
    }
    veiculos.append(veiculo)

    print(f"Veículo cadastrado com sucesso! Código: {codigo}")