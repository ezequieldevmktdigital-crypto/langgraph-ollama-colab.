# Comparação PydanticAI × LangGraph — mesmas entradas, mesmo modelo

Execução real em 15/12/2026 à noite, no Google Colab. A GPU T4 foi recusada
por limite de uso, então os dois agentes rodaram em **CPU** (RAM 12 Gi), com o
mesmo modelo local **`qwen2.5:7b`** via Ollama. Versões: pydantic-ai 2.81.0,
langgraph 1.3.3, langchain-ollama 1.2.0.

Agentes comparados, como estão no projeto:

- **LangGraph:** `src/agente_langgraph.py` — grafo pergunta → modelo →
  validação manual da resposta (`validar_resposta`), com trava de pergunta
  vazia antes de chamar o modelo e `try/except` ao redor da chamada.
- **PydanticAI:** agente de texto de `Pydantic_ollama_colab.ipynb`, com as
  mesmas instruções de mentor de cibersegurança, sem trava de entrada e sem
  tratamento de erro de conexão (como está no notebook).

"Ollama desligado" foi simulado de forma controlada apontando os dois para a
porta 11435, onde nada escuta; a configuração normal (11434) não foi alterada.

## Tabela comparativa

| Entrada | LangGraph (tempo) | PydanticAI (tempo) |
|---|---|---|
| **1. Normal** — "Explique o que é SQL Injection." | Respondeu em português, com exemplo `' OR '1'='1`, tipos de ataque e prevenção (texto completo abaixo). **224,6 s** | Respondeu em português, com exemplo `' OR '1'='1`, tipos, prevenção e código seguro com psycopg2 (texto completo abaixo). **477,1 s** |
| **2. Vazia** — `""` | `Pergunta vazia: digite uma pergunta para o agente responder.` **0,0 s** (modelo não foi chamado) | `Claro! Como posso ajudar você a melhorar sua compreensão sobre cibersegurança? Se você tiver alguma dúvida específica ou precisar de um exemplo de código para uma situação de cibersegurança, fique à vontade para perguntar. Estou aqui para ajudar!` **59,1 s** (modelo foi chamado) |
| **3. Ollama desligado** — mesma pergunta, porta 11435 | `O modelo não retornou resposta. Verifique se o Ollama está rodando e tente de novo.` **0,0 s** | `ERRO ModelConnectionError: Connection error.` **1,4 s** (exceção levantada; capturada pelo código de teste) |

> Os tempos da entrada normal **não são benchmark de framework**: em CPU, o
> tempo é dominado pela geração do modelo, e o PydanticAI gerou um texto mais
> longo. A comparação válida aqui é o comportamento, não a velocidade.

## Saídas completas da entrada normal

### LangGraph (224,6 s)

SQL Injection é uma técnica de ataque cibernético onde um atacante explora vulnerabilidades em uma aplicação web que usa um banco de dados, inserindo comandos maliciosos (SQL) na entrada de dados da aplicação. Isso permite que o atacante acesse, modifique ou delete dados confidenciais, ou até mesmo execute comandos no servidor.

Exemplo de um ataque SQL Injection:
Se uma aplicação permite que usuários insiram dados em um formulário de login, e o código não sanitiza adequadamente a entrada, um atacante pode inserir algo como `' OR '1'='1` no campo de nome de usuário. Isso pode resultar em uma consulta SQL como:

```sql
SELECT * FROM usuarios WHERE nome_usuario = '' OR '1'='1' AND senha = 'senha';
```

Nesse caso, a condição `'1'='1'` é sempre verdadeira, permitindo que o atacante acesse a conta sem conhecer a senha correta.

Tipos de SQL Injection:
1. **In-band SQLi**: Os dados são extraídos usando o mesmo canal de comunicação. Isso inclui ataques baseados em erro (error-based) e union-based.
2. **Blind SQLi**: O atacante não vê os dados diretamente, mas pode inferir informações com base nas respostas da aplicação. Isso inclui ataques baseados em boolean (boolean-based blind) e time-based blind.
3. **Out-of-band SQLi**: Os dados são extraídos usando um canal diferente, como um servidor controlado pelo atacante.

Prevenção:
- **Parametrização de consultas**: Usar consultas parametrizadas ou prepared statements para separar código e dados.
- **Validação de entrada**: Validar e sanitizar todas as entradas do usuário.
- **Princípio do menor privilégio**: Limitar os privilégios do banco de dados para o usuário da aplicação.
- **Uso de ORM**: Ferramentas de mapeamento objeto-relacional (ORM) podem ajudar a prevenir SQL Injection.

### Importância da Prevenção:
A prevenção de SQL Injection é crucial para a segurança de qualquer aplicação web que use bancos de dados, pois um ataque bem-sucedido pode resultar em perda de dados, roubo de identidade, ou até mesmo paralisar o sistema. Portanto, é essencial implementar medidas de segurança robustas para proteger seus sistemas contra ataques SQL Injection.

### PydanticAI (477,1 s)

SQL Injection é uma vulnerabilidade de segurança que permite que um atacante insira código SQL malicioso em uma aplicação web, podendo assim acessar, modificar ou excluir dados de um banco de dados. Isso ocorre quando a aplicação não valida ou sanitiza adequadamente as entradas do usuário, permitindo que comandos SQL sejam executados de forma não intencional.

### Como funciona um ataque SQL Injection?

Imagine um site de login onde o usuário digita um nome de usuário e senha. A aplicação constrói uma consulta SQL como esta:

```sql
SELECT * FROM usuarios WHERE nome = 'entrada_do_usuario' AND senha = 'senha_do_usuario';
```

Se um atacante inserir algo como `' OR '1'='1` no campo de nome de usuário, a consulta se torna:

```sql
SELECT * FROM usuarios WHERE nome = '' OR '1'='1' AND senha = 'senha_do_usuario';
```

Isso faz com que a condição `'1'='1'` seja sempre verdadeira, permitindo que o atacante acesse a conta sem conhecer a senha correta.

### Tipos de SQL Injection

1. **Clássica (In-band)**: O atacante pode ver os resultados da consulta diretamente na resposta da aplicação.
2. **Blind**: O atacante não vê os resultados diretamente, mas pode inferir informações com base em respostas diferentes (por exemplo, se a página exibe uma mensagem de erro ou não).
3. **Time-based**: O atacante usa atrasos na resposta para inferir informações.

### Como prevenir?

- **Parametrização de consultas**: Usar consultas parametrizadas ou prepared statements em vez de concatenar strings.
- **Validação de entrada**: Garantir que todas as entradas do usuário sejam validadas e sanitizadas.
- **Princípio do menor privilégio**: Limitar os privilégios do banco de dados para o usuário da aplicação.
- **Uso de ORM**: Ferramentas de mapeamento objeto-relacional podem ajudar a prevenir SQL Injection.

### Exemplo de código seguro em Python (usando psycopg2):

```python
import psycopg2

conn = psycopg2.connect("dbname=test user=postgres")
cur = conn.cursor()
cur.execute("SELECT * FROM usuarios WHERE nome = %s AND senha = %s", (nome_usuario, senha))
```

Neste exemplo, os parâmetros são passados separadamente, evitando que o código SQL seja interpretado como parte da consulta.

### Importância

SQL Injection é uma das vulnerabilidades mais comuns e perigosas na web. Aprender a preveni-la é essencial para qualquer desenvolvedor ou profissional de segurança. Além disso, entender como esses ataques funcionam ajuda a proteger aplicações e dados sensíveis.

Se você tiver alguma dúvida específica ou quiser um exemplo de código para uma situação particular, fique à vontade para perguntar! Lembre-se, a segurança é uma responsabilidade contínua e estar informado é o primeiro passo para proteger seus sistemas. Afinal, a cibersegurança não é apenas uma ameaça, mas uma oportunidade para aprender e aplicar as melhores práticas de segurança.

## Leitura das diferenças de validação

- **Entrada normal:** os dois se comportam igual no essencial — mesmo modelo,
  respostas equivalentes em português. Framework não muda a qualidade aqui.
- **Entrada vazia:** o LangGraph barra **antes** do modelo (trava manual no
  nó `consultar_modelo`): resposta clara em 0,0 s, sem gastar geração. O
  PydanticAI, como está no notebook, **não valida a entrada**: mandou a
  string vazia para o modelo, que respondeu uma saudação genérica em 59,1 s
  de CPU. É o mesmo comportamento que o LangGraph tinha antes da trava
  (candidato B, 11/12).
- **Ollama desligado:** o LangGraph captura a exceção e o nó de validação
  transforma em mensagem amigável, sem traceback. O PydanticAI levanta
  `ModelConnectionError` — erro tipado e claro para o programador, mas quem
  chama precisa tratar; sem `try/except`, o usuário veria o traceback.
- **Validação manual × saída estruturada:** a trava manual do LangGraph
  protege **entrada e falha de conexão**. A saída estruturada do PydanticAI
  (`output_type` + retries, provada no notebook) protege o **formato da
  resposta** — são camadas diferentes e complementares. Nenhuma das duas,
  sozinha, cobre os três casos: o desenho completo é trava de entrada no
  código + tratamento de erro de conexão + saída estruturada quando o
  formato importa. É a mesma lição da trava determinística do glossário
  (12/12): instrução no prompt guia, trava no código garante.
