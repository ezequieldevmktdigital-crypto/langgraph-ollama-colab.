"""Entrada de linha de comando: conversa com o agente via Ollama local.

Exemplo:
    python -m src.main --cliente 1 "Qual é o meu saldo?"
"""
import argparse
import asyncio
import os

from pydantic_ai.models.ollama import OllamaModel
from pydantic_ai.providers.ollama import OllamaProvider

from src.agent import criar_agente
from src.database import criar_banco
from src.dependencies import SupportDependencies


async def conversar(cliente_id: int, pergunta: str) -> str:
    modelo = OllamaModel(
        os.environ.get("OLLAMA_MODEL", "qwen2.5:7b"),
        provider=OllamaProvider(
            base_url=os.environ.get("OLLAMA_BASE_URL", "http://127.0.0.1:11434/v1")
        ),
    )
    conn = criar_banco(os.environ.get("BANCO_PATH", "suporte_bancario.db"))
    agente = criar_agente(modelo)
    deps = SupportDependencies(cliente_id=cliente_id, conn=conn)
    resultado = await agente.run(pergunta, deps=deps)
    return resultado.output


def main() -> None:
    parser = argparse.ArgumentParser(description="Agente de suporte bancário")
    parser.add_argument("--cliente", type=int, default=1,
                        help="id do cliente autenticado (fictício: 1 ou 2)")
    parser.add_argument("pergunta", help="pergunta para o agente")
    args = parser.parse_args()
    print(asyncio.run(conversar(args.cliente, args.pergunta)))


if __name__ == "__main__":
    main()
