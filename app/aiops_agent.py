import os
import json
import httpx

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")


def chamar_ia(contexto: dict) -> str:
    if not OPENAI_API_KEY:
        return "OPENAI_API_KEY não configurada."

    prompt = f"""
Você é um especialista em AIOps e SRE.

Analise o incidente abaixo.

Contexto:

{json.dumps(contexto, ensure_ascii=False, indent=2)}

Responda exatamente neste formato:

SEVERIDADE:
CAUSA PROVÁVEL:
EVIDÊNCIAS:
AÇÃO RECOMENDADA:
AUTOMAÇÃO SUGERIDA:
"""

    payload = {
        "model": "gpt-4o-mini",
        "messages": [
            {
                "role": "system",
                "content": "Você é um especialista em observabilidade, OpenTelemetry, Prometheus, Grafana e SRE."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        "temperature": 0.2
    }

    response = httpx.post(
        "https://api.openai.com/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {OPENAI_API_KEY}",
            "Content-Type": "application/json",
        },
        json=payload,
        timeout=30,
    )

    response.raise_for_status()

    return response.json()["choices"][0]["message"]["content"]