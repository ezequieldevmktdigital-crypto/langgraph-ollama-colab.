# Solução de problemas

## `This version requires zstd for extraction`

Causa: dependência `zstd` ausente.

Correção:

```python
!apt-get update -y
!apt-get install -y zstd
```

Depois, execute novamente o instalador do Ollama.

## `systemd is not running`

No Colab, o serviço systemd normalmente não está ativo. Inicie o servidor manualmente:

```python
!nohup ollama serve > /tmp/ollama.log 2>&1 &
```

Ou use o método Python com `subprocess.Popen` documentado no guia, que permite aguardar a API responder.

## `Warning: could not connect to a running Ollama instance`

Essa mensagem pode aparecer quando o cliente tenta contatar o servidor e ainda não há uma instância ativa. Verifique o cliente com `!ollama --version` e depois inicie o servidor.

## `curl: (7) Failed to connect to 127.0.0.1 port 11434`

Causa provável: o servidor não iniciou, encerrou ou ainda não ficou pronto.

Verifique:

```python
!cat /tmp/ollama.log
```

Depois teste:

```python
!curl http://127.0.0.1:11434/api/tags
```

Se o processo morreu, inicie-o novamente pela etapa 5 do guia.

## `/bin/bash: line 1: ollama: command not found`

Causas comuns:
- instalação não terminou;
- runtime do Colab foi reiniciado e o ambiente mudou;
- o diretório do executável não está no `PATH`.

Verifique:

```python
import shutil, os
print(shutil.which("ollama"))
print(os.environ.get("PATH"))
!ls -l /usr/local/bin/ollama
```

Se o arquivo existir, use o caminho absoluto `/usr/local/bin/ollama` ou acrescente `/usr/local/bin` ao PATH:

```python
import os
os.environ["PATH"] = "/usr/local/bin:" + os.environ["PATH"]
```

Se o arquivo não existir, execute novamente a instalação.

## O modelo `gpt-oss:20b` não carrega / erro de memória

O modelo pode exigir mais memória do que a sessão oferece. Verifique:

```python
!free -h
!nvidia-smi
```

`nvidia-smi` pode falhar se não houver GPU NVIDIA. Isso não impede necessariamente o uso de CPU, mas modelos grandes podem ficar lentos ou não caber na memória.

Alternativas:
- solicitar uma sessão Colab com mais memória/GPU, se disponível;
- usar um modelo menor compatível com Ollama e atualizar o nome do modelo no código;
- evitar manter outros modelos/processos pesados na sessão.

## O Colab desconectou ou reiniciou

O ambiente Colab é temporário. Após uma reinicialização:
- reinstale/inicialize o Ollama;
- inicie novamente `ollama serve`;
- confirme se o modelo ainda está disponível ou faça novo pull;
- reinstale as dependências Python, se necessário.

## Diagnóstico rápido

```python
!which ollama
!ollama --version
!ps aux | grep '[o]llama'
!curl -sS http://127.0.0.1:11434/api/tags
!free -h
```
