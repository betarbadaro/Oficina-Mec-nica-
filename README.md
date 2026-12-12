# Sistema de Gestão de Oficina Mecânica

Sistema em Python, executado no terminal, para gerenciar uma oficina mecânica:
cadastro de clientes e veículos, registro e acompanhamento de serviços e 
cálculo do faturamento.

Projeto desenvolvido como atividade prática em grupo da disciplina Lógica de Programação
em Python pela instittuição SERRATEC em parceria com Senai_RJ.

## Funcionalidades

| Opção | Funcionalidade        | Descrição |
|-------|-----------------------|-----------|
| 1     | Cadastro de Cliente   | Cadastra nome, telefone e CPF, com código gerado automaticamente |
| 2     | Cadastro de Veículo   | Vincula um veículo (marca, modelo, ano e placa) a um cliente |
| 3     | Registrar Serviço     | Registra um serviço para um veículo, a partir da placa |
| 4     | Listar Veículos       | Exibe todos os veículos cadastrados |
| 5     | Consultar Serviços    | Mostra os serviços de um veículo, a partir da placa |
| 6     | Finalizar Serviço     | Altera o status do serviço para "Finalizado" |
| 7     | Faturamento           | Mostra o relatório financeiro da oficina |
| 0     | Sair                  | Encerra o programa |

## Serviços Oferecidos

| Serviço                      | Valor     |
|------------------------------|-----------|
| Troca de óleo                | R$ 180,00 |
| Alinhamento                  | R$ 100,00 |
| Balanceamento                | R$ 80,00  |
| Revisão completa             | R$ 450,00 |
| Troca de pastilhas de freio  | R$ 250,00 |
| Diagnóstico eletrônico       | R$ 120,00 |

## Regras de negócio

- Não é permitido cadastrar cliente com nome vazio ou com CPF já existente.
- O telefone é obrigatório.
- Um veículo só pode ser cadastrado para um cliente já existente.
- Não é permitido cadastrar duas vezes a mesma placa.
- O ano de fabricação é validado.
- Um veículo pode ter vários serviços registrados.
- Todo serviço começa com o status **"Em andamento"**.
- Um serviço já finalizado não pode ser finalizado novamente.
- **Somente os serviços finalizados contam como faturamento recebido.**

## Conceitos utilizados

- Funções
- Listas e dicionários
- Estruturas condicionais (`if / elif / else`)
- Estruturas de repetição (`for` e `while`)
- Validação de dados de entrada (`try / except`)
- Biblioteca `datetime` para registrar datas

## Integrantes e divisão de tarefas

| Integrante                | Responsabilidade                          |
|---------------------------|-------------------------------------------|
| Erica Wong                | Cadastro de Cliente e Cadastro de Veículo |
| Roberta da Rocha Badaró   | Registrar Serviço e Faturamento           |
| Pamela Cordeiro           | Menu Principal e Listar Veículos          |
| Ana Karina Pereira Vieira | Finalizar Serviço e Consultar Serviços    |









