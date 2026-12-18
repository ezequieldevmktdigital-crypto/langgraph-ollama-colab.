# Agente de suporte bancário — PydanticAI

Estrutura preparada para o VS Code a partir do protótipo validado no Colab.
O ponto central é a injeção de dependências: `SupportDependencies` carrega o
`cliente_id` autenticado e a conexão com o banco em tempo de execução. O
modelo escolhe a ferramenta, mas nunca escolhe de qual cliente são os dados:
nenhuma ferramenta aceita `cliente_id` como argumento.

## Estrutura

```text
suporte-bancario-vscode/
├── src/
│   ├── dependencies.py   # SupportDependencies
│   ├── database.py       # SQLite fictício e formatação em reais
│   ├── agent.py          # agente, prompt dinâmico e ferramentas
│   └── main.py           # entrada de linha de comando (Ollama local)
├── tests/
│   └── test_isolamento.py
├── requirements.txt
├── .env.example
└── .gitignore
```

## Rodar no Windows (PowerShell)

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m src.main --cliente 1 "Qual é o meu saldo?"
```

Pré-requisito para a conversa real: Ollama rodando localmente com um modelo
baixado. O padrão é `qwen2.5:7b`; para usar outro, defina `OLLAMA_MODEL`
(ex.: `$env:OLLAMA_MODEL="qwen3:4b"` no PowerShell). Validado em 18/12/2026
no PC do autor com `qwen3:4b`: saldo do cliente 1, saldo do cliente 2 sem
dados do cliente 1 e pedido do saldo de outro cliente recusado sem vazamento.
Sem Ollama, rode os testes, que usam `TestModel` e não precisam de modelo:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

## Regras de segurança do desenho

- O `cliente_id` vem do código que chama (como após um login), nunca do modelo.
- Ferramentas só leem dados do cliente das dependências.
- Operações de escrita futuras (transferência, pagamento) exigem confirmação
  humana fora do modelo antes de executar.
- Banco e clientes aqui são fictícios; nenhum dado real entra neste projeto.
