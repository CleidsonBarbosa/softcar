# Soft Car

Sistema de gestao automotiva para lava-rapido e oficina. Gerencia clientes, veiculos, servicos, funcionarios, estoque e ordens de servico.

## Funcionalidades

- **Login** com autenticacao contra banco de dados
- **Dashboard** com metricas (servicos agendados, realizados, clientes, veiculos, receita total)
- **Clientes** -- cadastro, edicao, exclusao, busca
- **Carros** -- cadastro de veiculos vinculados a clientes
- **Servicos** -- catalogo de servicos com precos
- **Ordens de Servico** -- criacao com selecao de servicos, finalizacao
- **Funcionarios** -- cadastro com cargos (lavador/atendente)
- **Materiais/Estoque** -- controle de materiais

## Pre-requisitos

- Python 3.11+
- MySQL Server 8.0+
- pip (gerenciador de pacotes)

## Instalacao

```bash
# Clonar o repositorio
git clone https://github.com/seu-usuario/softcar.git
cd softcar

# Criar ambiente virtual
python -m venv venv

# Ativar ambiente virtual
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Instalar dependencias
pip install -r requirements.txt
```

## Configuracao do Banco de Dados

1. Criar o banco de dados no MySQL:
```sql
CREATE DATABASE softcar;
```

2. Importar o schema corrigido:
```bash
mysql -u root softcar < banco/banco.sql
```

3. (Opcional) Carregar dados de teste adicionais:
```bash
mysql -u root softcar < banco/script.sql
```

4. Configurar a conexao em `main.py` (linha 20):
```python
conexao = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",        # senha do MySQL
    database="softcar"
)
```

> O arquivo `banco/banco.sql` foi ajustado para uma estrutura mais consistente, com relacionamento correto entre clientes, carros, ordens e serviços.

## Executacao

```bash
python main.py
```

## Credenciais de Teste

O `banco/banco.sql` ja inclui funcionarios de teste. Use qualquer email/senha inseridos no schema.

## Estrutura do Projeto

```
softcar/
  main.py
  view/
    bemvindo.py
    tela_clientes.py
    tela_servicos.py
    tela_servico.py
    tela_materiais.py
    lista_funcionarios.py
  src/
    __init__.py
    config/
      database.py
    models/
      Cliente.py
      Carro.py
      Funcionario.py
      Servico.py
      Estoque.py
      OrdemServico.py
      OrdemServicoItem.py
    repositories/
      FuncionarioRepository.py
      ClienteRepository.py
      CarroRepository.py
      ServicoRepository.py
      EstoqueRepository.py
      OrdemServicoRepository.py
    services/
      AuthService.py
      DashboardService.py
      ClienteService.py
      CarroService.py
      ServicoService.py
      EstoqueService.py
      OrdemServicoService.py
    controllers/
      AuthController.py
      DashboardController.py
      ClienteController.py
      CarroController.py
      ServicoController.py
      EstoqueController.py
      OrdemServicoController.py
  banco/
    banco.sql
    db_config.py
  assets/
    ...
```

A arquitetura foi reorganizada para separar responsabilidades em MVC:
- Models: entidades do domínio
- Repositories: acesso ao banco
- Services: regras de negócio
- Controllers: fluxo de execução entre view e service
- Views: telas e interações com o usuário

## Stack

- **Frontend:** CustomTkinter (Python)
- **Backend:** Python 3.11
- **Banco de dados:** MySQL
- **Imagens:** Pillow

## Licenca

Projeto academico.
