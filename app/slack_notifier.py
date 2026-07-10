import os
import httpx

SLACK_WEBHOOK_URL = os.getenv("SLACK_WEBHOOK_URL")


def enviar_alerta(mensagem: str):
    if not SLACK_WEBHOOK_URL:
        print("SLACK_WEBHOOK_URL não configurada.")
        return

    try:
        response = httpx.post(
            SLACK_WEBHOOK_URL,
            json={
                "text": mensagem
            },
            timeout=15
        )

        response.raise_for_status()

    except Exception as e:
        print(f"Erro ao enviar mensagem para o Slack: {e}")
