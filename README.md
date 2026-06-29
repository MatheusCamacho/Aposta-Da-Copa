# Trabalho - Apostas da Copa 2026

Projeto simples em Python com PostgreSQL para cadastrar apostas da Copa do Mundo 2026.

## O que o sistema faz
- Incluir aposta
- Listar apostas em ordem de nome
- Alterar aposta
- Excluir aposta
- Simular resultado

## Estrutura dos arquivos
- `app.py` -> menu principal
- `db.py` -> conexão com o PostgreSQL
- `criar_tabela.py` -> cria a tabela apostas
- `incluir_aposta.py` -> cadastra aposta
- `listar_apostas.py` -> lista apostas em tabela
- `alterar_aposta.py` -> altera aposta
- `excluir_aposta.py` -> exclui aposta
- `simular_resultado.py` -> mostra os vencedores e divide o prêmio proporcionalmente

## Como usar
### 1. Criar ambiente virtual
```bash
python -m venv .venv
source .venv/bin/activate
```

### 2. Instalar dependências
```bash
pip install -r requirements.txt
```

### 3. Configurar banco
Crie um arquivo `.env` usando o `.env.example` como base.

Exemplo:
```env
DB_HOST=localhost
DB_NAME=apostas_copa
DB_USER=postgres
DB_PASSWORD=postgres
DB_PORT=5432
```

### 4. Criar banco no PostgreSQL
No terminal do PostgreSQL:
```sql
CREATE DATABASE apostas_copa;
```

### 5. Rodar o sistema
```bash
python app.py
```

## Como funciona a simulação
O sistema soma todo o dinheiro apostado.
Depois verifica quem apostou na seleção campeã.
O valor total é dividido proporcionalmente entre os vencedores.

Exemplo:
- João apostou R$ 10 no Brasil
- Maria apostou R$ 20 no Brasil
- Total entre os vencedores = R$ 30

Se o total geral apostado for R$ 90:
- João recebe 10/30 de 90 = R$ 30
- Maria recebe 20/30 de 90 = R$ 60
