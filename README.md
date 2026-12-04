# LangGraph + Ollama + GPT-OSS 20B no Google Colab

Projeto didático em português para preparar um ambiente no Google Colab, instalar e iniciar o Ollama, baixar o modelo `gpt-oss:20b` e criar um primeiro fluxo com LangGraph.

> **Importante:** o notebook documenta o procedimento e inclui verificações. A execução depende dos recursos disponibilizados pela sessão do Google Colab. O modelo `gpt-oss:20b` pode não caber na RAM/VRAM disponível; nesse caso, use uma sessão com mais memória ou adapte para um modelo menor compatível com Ollama.

## Estrutura

```text
langgraph-ollama-colab/
├── README.md
├── requirements.txt
├── .gitignore
├── docs/
│   ├── guia-passo-a-passo.md
│   └── solucoes-de-problemas.md
├── notebooks/
│   └── langgraph_ollama_gpt_oss_colab.ipynb
└── src/
    └── agente_langgraph.py
```

## Como usar

1. Baixe e extraia este ZIP.
2. Abra o [Google Colab](https://colab.research.google.com/).
3. Envie `notebooks/langgraph_ollama_gpt_oss_colab.ipynb` para o Colab.
4. Execute as células na ordem, sem pular as verificações.
5. Se o Colab reiniciar ou desconectar, repita a preparação do ambiente: os processos e arquivos temporários da sessão podem ser perdidos.
6. Para publicar no GitHub, crie um repositório e envie os arquivos desta pasta.

## Recursos utilizados

- Python no Google Colab
- Ollama como servidor local de modelos
- `gpt-oss:20b` como modelo de linguagem via Ollama
- LangChain Ollama (`langchain-ollama`)
- LangGraph (`langgraph`)

## Segurança e uso responsável

Use este projeto em ambiente de estudo. Não envie chaves, senhas, tokens, dados pessoais ou informações confidenciais ao modelo. Ao criar um agente de análise de vulnerabilidades, limite testes a sistemas próprios ou explicitamente autorizados.

## Observação sobre versões

As bibliotecas e o instalador do Ollama podem mudar. Se houver erro após uma atualização, consulte a documentação oficial:
- [Ollama](https://ollama.com/)
- [Ollama – biblioteca Python / integração](https://python.langchain.com/docs/integrations/chat/ollama/)
- [LangGraph](https://langchain-ai.github.io/langgraph/)
- [Google Colab](https://colab.research.google.com/)
