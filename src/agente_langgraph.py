from typing import TypedDict

from langchain_ollama import ChatOllama
from langgraph.graph import StateGraph, START, END


class Estado(TypedDict):
    pergunta: str
    resposta: str


def criar_agente(modelo: str = "gpt-oss:20b"):
    """Cria um grafo mínimo que envia a pergunta ao Ollama."""
    llm = ChatOllama(
        model=modelo,
        base_url="http://127.0.0.1:11434",
        temperature=0,
    )

    def consultar_modelo(estado: Estado):
        resultado = llm.invoke(estado["pergunta"])
        return {"resposta": resultado.content}

    grafo = StateGraph(Estado)
    grafo.add_node("consultar_modelo", consultar_modelo)
    grafo.add_edge(START, "consultar_modelo")
    grafo.add_edge("consultar_modelo", END)
    return grafo.compile()


if __name__ == "__main__":
    agente = criar_agente()
    saida = agente.invoke(
        {
            "pergunta": "Explique o que é SQL Injection.",
            "resposta": "",
        }
    )
    print(saida["resposta"])
