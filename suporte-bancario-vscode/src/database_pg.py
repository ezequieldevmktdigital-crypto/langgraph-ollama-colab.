"""Conexão PostgreSQL do agente, com a trava no banco.

O usuário do banco (agente_suporte) só tem SELECT, e o Row Level Security
só devolve linhas do cliente definido em app.cliente_id nesta sessão.
Mesmo um bug no código não enxerga dados de outro cliente.
"""
import psycopg
from psycopg.rows import dict_row


class ConexaoPostgres:
    """Adaptador mínimo: mesma interface execute/fetchone/fetchall do SQLite."""

    def __init__(self, conn):
        self._conn = conn

    def execute(self, sql: str, params=()):
        return self._conn.execute(sql.replace("?", "%s"), params)


def criar_conexao_postgres(database_url: str, cliente_id: int) -> ConexaoPostgres:
    conn = psycopg.connect(database_url, autocommit=True, row_factory=dict_row)
    # Quem define o cliente é o código que chama (como após um login),
    # nunca o modelo: o RLS usa este valor em todas as consultas da sessão.
    conn.execute("SELECT set_config('app.cliente_id', %s, false)", (str(cliente_id),))
    return ConexaoPostgres(conn)
