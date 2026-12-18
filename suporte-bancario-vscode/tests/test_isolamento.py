"""Isolamento entre clientes, sem modelo real (TestModel chama as ferramentas)."""
import asyncio
import unittest

from pydantic_ai.models.test import TestModel

from src.agent import criar_agente
from src.database import criar_banco
from src.dependencies import SupportDependencies


def retornos_das_ferramentas(resultado) -> dict:
    retornos = {}
    for msg in resultado.all_messages():
        for parte in getattr(msg, "parts", []):
            if type(parte).__name__ == "ToolReturnPart":
                retornos[parte.tool_name] = str(parte.content)
    return retornos


class TestIsolamento(unittest.TestCase):
    def setUp(self):
        self.conn = criar_banco()
        self.agente = criar_agente(TestModel())

    def rodar(self, cliente_id: int):
        deps = SupportDependencies(cliente_id=cliente_id, conn=self.conn)
        resultado = asyncio.run(
            self.agente.run("Qual é o meu saldo?", deps=deps)
        )
        return retornos_das_ferramentas(resultado)

    def test_cliente_1_so_ve_os_proprios_dados(self):
        retornos = self.rodar(1)
        self.assertIn("R$ 5.230,75", retornos["consultar_saldo"])
        self.assertIn("Salário", retornos["ultimas_transacoes"])
        self.assertNotIn("Farmácia", retornos["ultimas_transacoes"])

    def test_cliente_2_so_ve_os_proprios_dados(self):
        retornos = self.rodar(2)
        self.assertIn("R$ 812,40", retornos["consultar_saldo"])
        self.assertIn("Farmácia", retornos["ultimas_transacoes"])
        self.assertNotIn("Salário", retornos["ultimas_transacoes"])


if __name__ == "__main__":
    unittest.main()
