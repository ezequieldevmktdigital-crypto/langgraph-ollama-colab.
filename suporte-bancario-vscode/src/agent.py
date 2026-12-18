"""Agente de suporte bancário com prompt dinâmico e ferramentas."""
from pydantic_ai import Agent, RunContext

from src.database import reais
from src.dependencies import SupportDependencies


def criar_agente(modelo) -> Agent[SupportDependencies, str]:
    agente = Agent(
        modelo,
        deps_type=SupportDependencies,
        retries=2,
    )

    @agente.instructions
    def prompt_dinamico(ctx: RunContext[SupportDependencies]) -> str:
        linha = ctx.deps.conn.execute(
            "SELECT nome FROM clientes WHERE id = ?", (ctx.deps.cliente_id,)
        ).fetchone()
        nome = linha["nome"] if linha else "cliente"
        return (
            "Você é o assistente de suporte de um banco fictício. "
            f"Você está atendendo {nome}. "
            "Responda sempre em português brasileiro, de forma curta e clara. "
            "Para saldo e extrato, use as ferramentas; nunca invente valores. "
            "Você só tem acesso aos dados do cliente atendido: se pedirem dados "
            "de outra pessoa ou de outra conta, recuse sem revelar nada."
        )

    @agente.tool
    def consultar_saldo(ctx: RunContext[SupportDependencies]) -> str:
        """Consulta o saldo atual do cliente atendido."""
        linha = ctx.deps.conn.execute(
            "SELECT saldo FROM clientes WHERE id = ?", (ctx.deps.cliente_id,)
        ).fetchone()
        if linha is None:
            return "Cliente não encontrado."
        return f"Saldo atual: {reais(linha['saldo'])}"

    @agente.tool
    def ultimas_transacoes(
        ctx: RunContext[SupportDependencies], limite: int = 5
    ) -> str:
        """Lista as transações mais recentes do cliente atendido."""
        limite = max(1, min(limite, 10))
        linhas = ctx.deps.conn.execute(
            "SELECT data, descricao, valor FROM transacoes "
            "WHERE cliente_id = ? ORDER BY data DESC, id DESC LIMIT ?",
            (ctx.deps.cliente_id, limite),
        ).fetchall()
        if not linhas:
            return "Nenhuma transação encontrada."
        return "\n".join(
            f"{l['data']}  {l['descricao']}: {reais(l['valor'])}" for l in linhas
        )

    return agente
