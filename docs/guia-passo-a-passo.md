# Guia passo a passo: Ollama, GPT-OSS 20B e LangGraph no Google Colab

Este guia registra o fluxo completo de preparação. Execute as etapas na ordem.

## 1. Criar o notebook

1. Acesse https://colab.research.google.com/
2. Crie um notebook Python.
3. Em **Ambiente de execução → Alterar tipo de ambiente de execução**, escolha GPU se houver disponibilidade.
4. Salve uma cópia no Google Drive.

A GPU não é garantida em todas as contas/sessões. A disponibilidade e a memória variam.

## 2. Instalar dependência de extração (zstd)

Em uma célula do Colab:

```python
!apt-get update -y
!apt-get install -y zstd
```

O pacote `zstd` é necessário para extrair o arquivo de instalação do Ollama em ambientes nos quais ele não esteja disponível.

## 3. Instalar o Ollama

```python
!curl -fsSL https://ollama.com/install.sh | sh
```

Mensagens como `systemd is not running` podem aparecer no Colab porque o ambiente de notebook não é uma distribuição Linux com o serviço systemd convencional ativo. Isso, por si só, não significa que a instalação falhou.

O aviso de não detecção de GPU também não prova que a instalação falhou. Significa que o instalador não identificou automaticamente uma GPU NVIDIA/AMD naquele momento.

## 4. Verificar o executável

```python
import shutil
import os

ollama_bin = shutil.which("ollama")
print("Executável:", ollama_bin)
print("PATH:", os.environ.get("PATH"))

if ollama_bin is None:
    # Caminho comum após a instalação no Colab
    candidato = "/usr/local/bin/ollama"
    if os.path.isfile(candidato) and os.access(candidato, os.X_OK):
        ollama_bin = candidato

if ollama_bin is None:
    raise RuntimeError(
        "O comando ollama não foi encontrado. "
        "Confira a saída da instalação e execute novamente a etapa 3."
    )

print("Versão:")
!ollama --version
```

A mensagem `Warning: could not connect to a running Ollama instance` ao executar `ollama --version` pode surgir em algumas versões mesmo quando o cliente está instalado. O teste decisivo do servidor será feito na próxima etapa.

## 5. Iniciar o servidor Ollama no Colab

Como o Colab normalmente não usa systemd para iniciar serviços, inicie o servidor manualmente:

```python
import subprocess
import time
import urllib.request
import urllib.error
from pathlib import Path

# Se já houver um servidor respondendo, não inicie outro.
api_url = "http://127.0.0.1:11434/api/tags"

def ollama_api_responde():
    try:
        with urllib.request.urlopen(api_url, timeout=3) as response:
            return response.status == 200
    except Exception:
        return False

if not ollama_api_responde():
    log_path = "/tmp/ollama.log"
    log_file = open(log_path, "w")
    ollama_process = subprocess.Popen(
        [ollama_bin, "serve"],
        stdout=log_file,
        stderr=subprocess.STDOUT,
        start_new_session=True
    )

    for tentativa in range(30):
        if ollama_api_responde():
            print("Servidor Ollama iniciado e API respondendo.")
            break
        if ollama_process.poll() is not None:
            raise RuntimeError(
                f"O processo Ollama encerrou. Consulte {log_path}"
            )
        time.sleep(2)
    else:
        raise RuntimeError(
            f"A API não respondeu em 60 segundos. Consulte {log_path}"
        )
else:
    print("Já existe um servidor Ollama respondendo.")
```

Confirme a API:

```python
import urllib.request
print(urllib.request.urlopen(
    "http://127.0.0.1:11434/api/tags"
).read().decode())
```

Uma resposta JSON com a propriedade `models` indica que a API respondeu. Se a lista estiver vazia, ainda não há modelos baixados.

## 6. Baixar GPT-OSS 20B

```python
!ollama pull gpt-oss:20b
```

O download pode ser grande e demorar. Não interrompa a célula. O sucesso do download não garante que o modelo conseguirá ser carregado na memória da sessão.

## 7. Conferir se o modelo está disponível

```python
!ollama list
```

Procure `gpt-oss:20b` na lista.

## 8. Testar o modelo diretamente

```python
!ollama run gpt-oss:20b "Explique, em português, o que é uma vulnerabilidade SQL Injection."
```

Se houver erro de memória, a sessão não dispõe de RAM/VRAM suficiente para carregar o modelo. Não é um erro do LangGraph. Troque para uma sessão com mais recursos ou escolha um modelo menor disponível no Ollama.

## 9. Instalar LangGraph e integração Ollama

```python
%pip install -U langgraph langchain-ollama
```

Após a instalação, se o Colab solicitar reinício do ambiente Python, reinicie o ambiente e execute novamente as células necessárias para iniciar o Ollama. A instalação dos pacotes Python e o processo Ollama são componentes separados.

## 10. Criar um primeiro fluxo LangGraph

```python
from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from langchain_ollama import ChatOllama

# O servidor Ollama deve estar ativo na porta 11434.
llm = ChatOllama(
    model="gpt-oss:20b",
    base_url="http://127.0.0.1:11434",
    temperature=0
)

class Estado(TypedDict):
    pergunta: str
    resposta: str

def consultar_modelo(estado: Estado):
    mensagem = llm.invoke(estado["pergunta"])
    return {"resposta": mensagem.content}

grafo = StateGraph(Estado)
grafo.add_node("consultar_modelo", consultar_modelo)
grafo.add_edge(START, "consultar_modelo")
grafo.add_edge("consultar_modelo", END)

app = grafo.compile()

resultado = app.invoke({
    "pergunta": "Explique o que é SQL Injection.",
    "resposta": ""
})

print(resultado["resposta"])
```

Esse exemplo demonstra um grafo mínimo: recebe uma pergunta, executa um nó que consulta o modelo e devolve a resposta.

## 11. Próxima evolução do projeto

Depois de validar o fluxo básico, evolua gradualmente:

1. Definir um estado com pergunta, contexto, ativo autorizado, evidências e resultado.
2. Criar nós separados para coleta de contexto, análise, classificação de risco e recomendações.
3. Adicionar ramificações condicionais conforme a gravidade.
4. Persistir estado/memória com um checkpointer do LangGraph.
5. Criar testes com cenários fictícios e controlados.

Não considere uma resposta do modelo como prova técnica de vulnerabilidade. Valide conclusões com evidências e ferramentas apropriadas em ativos autorizados.
