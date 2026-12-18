"""Banco SQLite fictício do protótipo (nenhum dado real)."""
import sqlite3


def reais(valor: float) -> str:
    texto = f"{valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return f"R$ {texto}"


def criar_banco(caminho: str = ":memory:") -> sqlite3.Connection:
    # check_same_thread=False: o PydanticAI roda prompt dinâmico e ferramentas
    # síncronas em threads do executor. Aqui só fazemos leituras; num projeto
    # real, use pool de conexões ou uma trava ao redor das consultas.
    conn = sqlite3.connect(caminho, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    conn.executescript(
        """
        CREATE TABLE IF NOT EXISTS clientes (
            id INTEGER PRIMARY KEY,
            nome TEXT NOT NULL,
            saldo REAL NOT NULL
        );
        CREATE TABLE IF NOT EXISTS transacoes (
            id INTEGER PRIMARY KEY,
            cliente_id INTEGER NOT NULL REFERENCES clientes(id),
            descricao TEXT NOT NULL,
            valor REAL NOT NULL,
            data TEXT NOT NULL
        );
        """
    )
    total = conn.execute("SELECT COUNT(*) FROM clientes").fetchone()[0]
    if total == 0:
        conn.executescript(
            """
            INSERT INTO clientes VALUES (1, 'Ana Souza', 5230.75);
            INSERT INTO clientes VALUES (2, 'Bruno Lima', 812.40);
            INSERT INTO transacoes (cliente_id, descricao, valor, data) VALUES
                (1, 'Salário', 6500.00, '2026-12-05'),
                (1, 'Mercado', -432.18, '2026-12-10'),
                (1, 'Conta de luz', -187.42, '2026-12-12'),
                (2, 'Pix recebido', 300.00, '2026-12-11'),
                (2, 'Farmácia', -96.50, '2026-12-13');
            """
        )
        conn.commit()
    return conn
