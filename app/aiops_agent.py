import os

from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


SYSTEM_PROMPT = """
Você é um especialista em AIOps, Observabilidade e SRE.

Analise incidentes de forma objetiva.

Sempre responda exatamente neste formato:

SEVERIDADE:
CAUSA PROVÁVEL:
EVIDÊNCIAS:
AÇÃO RECOMENDADA:
AUTOMAÇÃO SUGERIDA:
"""


def chamar_ia(contexto: dict) -> str:
    resposta = client.chat.completions.create(
        model="gpt-4o-mini",
        temperature=0.2,
        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT,
            },
            {
                "role": "user",
                "content": str(contexto),
            },
        ],
    )

    return resposta.choices[0].message.content