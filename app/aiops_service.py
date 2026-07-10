from aiops_agent import chamar_ia
from slack_notifier import enviar_alerta


def analisar_incidente(contexto: dict) -> dict:
    """
    Executa o fluxo completo de AIOps:
    1. Analisa o incidente com IA.
    2. Envia o relatório para o Slack.
    3. Retorna o resultado para a API.
    """

    relatorio = chamar_ia(contexto)

    mensagem = (
        "🤖 *RELATÓRIO AIOPS*\n\n"
        "```\n"
        f"{relatorio}\n"
        "```"
    )

    enviar_alerta(mensagem)

    return {
        "contexto": contexto,
        "relatorio": relatorio,
    }