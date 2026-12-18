"""Dependências injetadas no agente em tempo de execução."""
import sqlite3
from dataclasses import dataclass


@dataclass
class SupportDependencies:
    """Contexto do atendimento: quem é o cliente e onde estão os dados.

    Quem preenche é o código que chama o agente (como após um login).
    O modelo recebe o efeito disso no prompt e nas ferramentas, mas não
    escolhe nem altera o cliente atendido.
    """

    cliente_id: int
    conn: sqlite3.Connection
