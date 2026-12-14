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
    telefone = ler_texto("Telefone: ")

    # verificar CPF duplicado
    for cliente in clientes:
        if cliente["cpf"] == cpf:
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

def buscar_veiculo_por_placa(placa):  # Função para Registrar um serviço
    for veiculo in veiculos:
        if veiculo["placa"] == placa:
            return veiculo
    return None

def registrar_servico():

    print("\n -------REGISTRAR SERVIÇO ------")

    if len(veiculos) == 0:
        print("Não existem veícuos cadastrados.")
        return

    placa = ler_texto("Placa do veículo: ").upper().replace("-", "").replace(" ","")   # verificar se o veiculo está cadastrado
    veiculo = buscar_veiculo_por_placa(placa)

    if veiculo is None:
        print("ERRO: Veículo não cadastrado.")
        return

    print(f"Veículo : {veiculo["marca"]} {veiculo["modelo"]} ({veiculo["ano"]}) - Placa {veiculo["placa"]}")


    print("\n Serviços disponíveis:")
    for numero, item in tabela_servicos.items():
        print(f"{numero} - {item["descricao"]:<30} {formatar_valor(item["valor"])}")

    while True:
        opcao = ler_inteiro("Escolha o serviço: ")
        if opcao in tabela_servicos:
            break
        print("Opção inválida! Escolha um dos serviços da lista.")

    servico_escolhido = tabela_servicos[opcao]

    codigo = gerar_codigo(servicos)

    servico = {

        "codigo": codigo,
        "codigo_veiculo": veiculo["codigo"],
        "placa": veiculo["placa"],
        "descricao": servico_escolhido["descricao"],
        "valor": servico_escolhido["valor"],
        "data_entrada": datetime.now().strftime("%d/%m/%Y %H:%M"),
        "data_conclusao": None,
        "status": "Em andamento"
    }
    servicos.append(servico)

    print(f'Serviço "{servico["descricao"]}" registrado com sucesso! Código: {codigo}')
    print(f'Valor: {formatar_valor(servico["valor"])} | Status: {servico["status"]}')

# Listar veiculos
def listar_veiculos():
    print("Lista de veiculos")

    if len(veiculos)==0:   
        print("Não existem veículos cadastrados!")
        return

    for veiculo in veiculos:
        cliente_nome = "Não encontrado"

        for cliente in clientes:
            if cliente["codigo"]== veiculo["codigo_cliente"]:
                 cliente_nome = cliente["nome"]
                 break
        print("Código:", veiculo["codigo"])
        print("Proprietário:", cliente_nome)
        print("Marca:", veiculo["marca"])
        print("Modelo:", veiculo["modelo"])
        print("Ano:", veiculo["ano"])
        print("Placa:", veiculo["placa"])

def faturamento():

    print("\n--- FATURAMENTO DA OFICINA ----")

    if len(servicos) == 0:
        print("Não existem serviços registrados.")
        return

    qt_andamento = 0
    qt_finalizados = 0
    total_andamento = 0.0
    total_finalizados = 0.0

    for servico in servicos:
        if servico["status"] == "Finalizado":
            qt_finalizados += 1
            total_finalizados += servico["valor"]
        else:
            qt_andamento += 1
            total_andamento += servico["valor"]

    print(f"Total de serviços registrados:       {len(servicos)}")
    print(f"Serviços em andamento:               {qt_andamento}")
    print(f"Serviços finalizados:                {qt_finalizados}")
    print("-" * 40)
    print(f"Valor dos serviços finalizados:      {formatar_valor(total_finalizados)}")
    print(f"Valor dos serviços em andamento:     {formatar_valor(total_andamento)}")
    print("-" * 40)

    print(f"FATURAMENTO GERAL (recebido):        {formatar_valor(total_finalizados)}")

def consultar_servicos():
    print("\n---- CONSULTAR SERVIÇOS ----")

    if len(servicos) == 0:
        print("Não existem serviços registrados!")
        return

    placa = ler_texto("Placa do veículo: ").upper().replace("-", "").replace(" ", "")

    veiculo = buscar_veiculo_por_placa(placa)

    if veiculo is None:
        print("Veículo não encontrado!")
        return

    print("\n---- DADOS DO VEÍCULO ----")
    print(f"Marca/Modelo: {veiculo['marca']} {veiculo['modelo']}")
    print(f"Ano: {veiculo['ano']}")
    print(f"Placa: {veiculo['placa']}")

    cliente_responsavel = None
    for cliente in clientes:
        if cliente["codigo"] == veiculo["codigo_cliente"]:
            cliente_responsavel = cliente
            break

    if cliente_responsavel is not None:
        print(f"Cliente: {cliente_responsavel['nome']}")

    servicos_do_veiculo = [s for s in servicos if s["codigo_veiculo"] == veiculo["codigo"]]

    if len(servicos_do_veiculo) == 0:
        print("\nEste veículo não possui serviços registrados.")
        return

    print("\n---- SERVIÇOS ----")
    for servico in servicos_do_veiculo:
        print(f"Código: {servico['codigo']}")
        print(f"Descrição: {servico['descricao']}")
        print(f"Data de entrada: {servico['data_entrada']}")
        print(f"Valor: {formatar_valor(servico['valor'])}")
        print(f"Situação: {servico['status']}")
        print("-" * 30)


def finalizar_servico():
    print("\n---- FINALIZAR SERVIÇO ----")

    if len(servicos) == 0:
        print("Não existem serviços registrados!")
        return

    codigo = ler_inteiro("Código do serviço: ")

    servico_encontrado = None
    for servico in servicos:
        if servico["codigo"] == codigo:
            servico_encontrado = servico
            break

    if servico_encontrado is None:
        print("Serviço não encontrado!")
        return

    if servico_encontrado["status"] == "Finalizado":
        print("Este serviço já está finalizado!")
        return

    servico_encontrado["status"] = "Finalizado"
    servico_encontrado["data_conclusao"] = datetime.now().strftime("%d/%m/%Y %H:%M")

    print("Serviço finalizado com sucesso!")

def popular_dados():

    with open("dados_teste.json", "r", encoding="utf-8") as arquivo:# função with abre e fecha o arquivo

        texto = arquivo.read() # lê o texto
    dados = json.loads(texto) # transforma o texto em dicionario

    for cliente in dados ["clientes"]:
        clientes.append(cliente)

    for veiculo in dados["veiculos"]:
        veiculos.append(veiculo)

    for servico in dados["servicos"]:
        servicos.append(servico)
    print("Dados teste carregados!")             

# Menu principal
def main():
    while True:
        print("\n=====OFICINA MECANICA=====")
        print("1-Cadastro de cliente")
        print("2-Cadastro de veículo")
        print("3-Registrar Serviço")
        print("4-Listar Veículos")
        print("5-Consultar Serviços")
        print("6-Finalizar Serviço")
        print("7-Faturamento")
        print("0-Sair do Programa!")

        try:
            opcao = int(input("Escolha uma opção:"))

            if opcao == 1:
                cadastrar_cliente()
            elif opcao == 2:
                cadastrar_veiculo()
            elif opcao == 3:
                registrar_servico()
            elif opcao==4:
                listar_veiculos()
            elif opcao==5:
                consultar_servicos()
            elif opcao==6:
                finalizar_servico()
            elif opcao==7:
                faturamento()
            elif opcao == 0:
                print("Saindo do programa!")
                break
            else:
                print("Opção inválida")   
        except ValueError:
            print("Digite uma opção valida:")

# Exportação e Importação:
def _garantir_extensao(nome_arquivo, extensao):
    nome_arquivo = nome_arquivo.strip()
    if not nome_arquivo.lower().endswith(extensao.lower()):
        return f"{nome_arquivo}{extensao}"
    return nome_arquivo


def exportar_dados_json():
    print("\n---- EXPORTAR DADOS (JSON) ----")
    nome_digitado = input("Nome do arquivo (Enter para 'oficina_dados.json'): ").strip()
    caminho = _garantir_extensao(nome_digitado if nome_digitado else "oficina_dados.json", ".json")

    dados = {
        "clientes": clientes,
        "veiculos": veiculos,
        "servicos": servicos
    }

    try:
        with open(caminho, "w", encoding="utf-8") as arquivo:
            json.dump(dados, arquivo, ensure_ascii=False, indent=4)
        print(f"Dados exportados com sucesso para '{caminho}'!")
    except OSError as erro:
        print(f"Erro ao salvar o arquivo: {erro}")


def _importar_json(caminho):
    with open(caminho, "r", encoding="utf-8") as arquivo:
        dados = json.load(arquivo)

    if not isinstance(dados, dict):
        print("Formato JSON inválido!")
        return

    mapa_clientes = {}
    mapa_veiculos = {}
    importados_c = importados_v = importados_s = 0

    for cliente in dados.get("clientes", []):
        cpf = str(cliente["cpf"]).strip()
        existente = next((c for c in clientes if c["cpf"] == cpf), None)
        cod_antigo = cliente.get("codigo")

        if existente:
            if cod_antigo is not None:
                mapa_clientes[cod_antigo] = existente["codigo"]
            continue

        novo_cod = gerar_codigo(clientes)
        clientes.append({
            "codigo": novo_cod,
            "nome": str(cliente["nome"]).strip(),
            "telefone": str(cliente["telefone"]).strip(),
            "cpf": cpf
        })
        if cod_antigo is not None:
            mapa_clientes[cod_antigo] = novo_cod
        importados_c += 1

    for veiculo in dados.get("veiculos", []):
        placa = str(veiculo["placa"]).upper().replace("-", "").replace(" ", "")
        existente = buscar_veiculo_por_placa(placa)
        cod_antigo = veiculo.get("codigo")

        if existente:
            if cod_antigo is not None:
                mapa_veiculos[cod_antigo] = existente["codigo"]
            continue

        cod_cliente_orig = int(veiculo["codigo_cliente"])
        cod_cliente_final = mapa_clientes.get(cod_cliente_orig, cod_cliente_orig)

        if not any(c["codigo"] == cod_cliente_final for c in clientes):
            continue

        novo_cod = gerar_codigo(veiculos)
        veiculos.append({
            "codigo": novo_cod,
            "codigo_cliente": cod_cliente_final,
            "marca": str(veiculo["marca"]).strip(),
            "modelo": str(veiculo["modelo"]).strip(),
            "ano": int(veiculo["ano"]),
            "placa": placa
        })
        if cod_antigo is not None:
            mapa_veiculos[cod_antigo] = novo_cod
        importados_v += 1

    for servico in dados.get("servicos", []):
        placa = str(servico.get("placa", "")).upper().replace("-", "").replace(" ", "")
        veiculo = buscar_veiculo_por_placa(placa) if placa else None

        if veiculo is None and "codigo_veiculo" in servico:
            cod_v_orig = int(servico["codigo_veiculo"])
            cod_v_final = mapa_veiculos.get(cod_v_orig, cod_v_orig)
            veiculo = next((v for v in veiculos if v["codigo"] == cod_v_final), None)

        if veiculo is None:
            continue

        servicos.append({
            "codigo": gerar_codigo(servicos),
            "codigo_veiculo": veiculo["codigo"],
            "placa": veiculo["placa"],
            "descricao": str(servico["descricao"]).strip(),
            "valor": float(servico["valor"]),
            "data_entrada": servico.get("data_entrada") or datetime.now().strftime("%d/%m/%Y %H:%M"),
            "data_conclusao": servico.get("data_conclusao"),
            "status": servico.get("status", "Em andamento")
        })
        importados_s += 1

    print(f"Importação JSON concluída! ({importados_c} clientes, {importados_v} veículos, {importados_s} serviços)")


def _importar_csv(caminho, tipo_dado):
    with open(caminho, "r", encoding="utf-8-sig", newline="") as arquivo:
        amostra = arquivo.read(1024)
        arquivo.seek(0)
        delimitador = ";" if amostra.count(";") > amostra.count(",") else ","
        leitor = csv.DictReader(arquivo, delimiter=delimitador)

        if leitor.fieldnames is None:
            print("Arquivo CSV vazio ou inválido!")
            return

        total_importados = 0

        for linha in leitor:
            if tipo_dado == "clientes":
                cpf = linha["cpf"].strip()
                if any(c["cpf"] == cpf for c in clientes):
                    continue
                clientes.append({
                    "codigo": gerar_codigo(clientes),
                    "nome": linha["nome"].strip(),
                    "telefone": linha["telefone"].strip(),
                    "cpf": cpf
                })
                total_importados += 1

            elif tipo_dado == "veiculos":
                placa = linha["placa"].upper().replace("-", "").replace(" ", "")
                cod_cliente = int(linha["codigo_cliente"])
                if buscar_veiculo_por_placa(placa) is not None or not any(c["codigo"] == cod_cliente for c in clientes):
                    continue
                veiculos.append({
                    "codigo": gerar_codigo(veiculos),
                    "codigo_cliente": cod_cliente,
                    "marca": linha["marca"].strip(),
                    "modelo": linha["modelo"].strip(),
                    "ano": int(linha["ano"]),
                    "placa": placa
                })
                total_importados += 1

            elif tipo_dado == "servicos":
                placa = linha.get("placa", "").upper().replace("-", "").replace(" ", "")
                veiculo = buscar_veiculo_por_placa(placa) if placa else None
                if veiculo is None and "codigo_veiculo" in linha and linha["codigo_veiculo"].strip():
                    cod_v = int(linha["codigo_veiculo"])
                    veiculo = next((v for v in veiculos if v["codigo"] == cod_v), None)
                if veiculo is None:
                    continue

                data_conclusao = linha.get("data_conclusao", "").strip()
                servicos.append({
                    "codigo": gerar_codigo(servicos),
                    "codigo_veiculo": veiculo["codigo"],
                    "placa": veiculo["placa"],
                    "descricao": linha["descricao"].strip(),
                    "valor": float(str(linha["valor"]).replace(",", ".")),
                    "data_entrada": linha.get("data_entrada", "").strip() or datetime.now().strftime("%d/%m/%Y %H:%M"),
                    "data_conclusao": data_conclusao if data_conclusao else None,
                    "status": linha.get("status", "").strip() or "Em andamento"
                })
                total_importados += 1

    print(f"{total_importados} registro(s) de {tipo_dado} importado(s) do CSV com sucesso!")


def importar_dados():
    print("\n---- IMPORTAR DADOS (JSON / CSV) ----")
    caminho = ler_texto("Caminho ou nome do arquivo (.json ou .csv): ")

    if not os.path.exists(caminho):
        print("Arquivo não encontrado!")
        return

    extensao = os.path.splitext(caminho)[1].lower()

    try:
        if extensao == ".json":
            _importar_json(caminho)
        elif extensao == ".csv":
            print("Qual cadastro este CSV contém?")
            print("1 - Clientes")
            print("2 - Veículos")
            print("3 - Serviços")

            while True:
                tipo = ler_inteiro("Escolha o tipo: ")
                if tipo == 1:
                    _importar_csv(caminho, "clientes")
                    break
                elif tipo == 2:
                    _importar_csv(caminho, "veiculos")
                    break
                elif tipo == 3:
                    _importar_csv(caminho, "servicos")
                    break
                print("Opção inválida! Escolha 1, 2 ou 3.")
        else:
            print("Formato não suportado! Use um arquivo .json ou .csv.")
    except (KeyError, ValueError, json.JSONDecodeError, csv.Error, OSError) as erro:
        print(f"Erro ao importar arquivo: {erro}")


def exportacao_importacao():
    while True:
        print("\n---- EXPORTAÇÃO E IMPORTAÇÃO ----")
        print("1 - Exportar cadastros e serviços (JSON)")
        print("2 - Importar cadastros/serviços (JSON ou CSV)")
        print("0 - Voltar")

        opcao = ler_inteiro("Escolha uma opção: ")

        if opcao == 1:
            exportar_dados_json()
        elif opcao == 2:
            importar_dados()
        elif opcao == 0:
            break
        else:
            print("Opção inválida!")


# ==========================================
# MENU PRINCIPAL E INICIALIZAÇÃO
# ==========================================

def main():
    while True:
        print("\n===== OFICINA MECÂNICA =====")
        print("1 - Cadastro de Cliente")
        print("2 - Cadastro de Veículo")
        print("3 - Registrar Serviço")
        print("4 - Listar Veículos")
        print("5 - Consultar Serviços")
        print("6 - Finalizar Serviço")
        print("7 - Faturamento")
        print("9 - Exportação e Importação")
        print("0 - Sair do Programa")

        try:
            opcao = int(input("Escolha uma opção: "))

            if opcao == 1:
                cadastrar_cliente()
            elif opcao == 2:
                cadastrar_veiculo()
            elif opcao == 3:
                registrar_servico()
            elif opcao == 4:
                listar_veiculos()
            elif opcao == 5:
                consultar_servicos()
            elif opcao == 6:
                finalizar_servico()
            elif opcao == 7:
                faturamento()
            elif opcao == 9:
                exportacao_importacao()
            elif opcao == 0:
                print("Saindo do programa!")
                break
            else:
                print("Opção inválida!")
        except ValueError:
            print("Digite uma opção válida!")


if __name__ == "__main__":
    if os.path.exists("dados_teste.json"):
        popular_dados()
    main()
