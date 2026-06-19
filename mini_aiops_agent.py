import os
import json
import httpx


OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")


def chamar_ia(contexto: dict) -> str:
    if not OPENAI_API_KEY:
        raise RuntimeError("OPENAI_API_KEY não configurada no ambiente.")

    prompt = f"""
Você é um mini agente AIOps/SRE.

Analise o incidente abaixo e responda em português, de forma objetiva,
como se fosse uma recomendação para uma equipe técnica.

Contexto observado:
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
                "content": "Você é um agente AIOps especialista em observabilidade, SRE, métricas, logs e traces."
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
            "Content-Type": "application/json"
        },
        json=payload,
        timeout=30
    )

    response.raise_for_status()
    data = response.json()
    return data["choices"][0]["message"]["content"]


def main():
    contexto = {
        "fluxo": "contratacao-plano",
        "status": "degradado",
        "latencia_ms": 733,
        "erro_detectado": True,
        "metricas": [
            "cliente.fluxo.degradado.total",
            "api.erros.total",
            "api.latencia.ms"
        ],
        "log_relevante": "AIOPS_SIGNAL: Degradação detectada no fluxo crítico de contratação de plano",
        "trace": {
            "trace_principal": "fluxo-cliente-telecom",
            "spans": [
                {"nome": "validar-cliente", "duracao_ms": 50},
                {"nome": "consultar-elegibilidade", "duracao_ms": 80},
                {"nome": "ativar-plano", "duracao_ms": 601}
            ],
            "gargalo_observado": "ativar-plano"
        }
    }

    print("\n🤖 Mini Agente AIOps — Análise de Incidente\n")
    print("Contexto recebido da observabilidade:")
    print(json.dumps(contexto, ensure_ascii=False, indent=2))

    print("\nAnálise da IA:\n")
    analise = chamar_ia(contexto)
    print(analise)

    print("\nAutomação executada:")
    if "ALTA" in analise.upper() or "CRÍTICA" in analise.upper():
        print("➡️  Abrir incidente e escalar para equipe SRE.")
    else:
        print("➡️  Registrar ocorrência e manter monitoramento.")


if __name__ == "__main__":
    main()