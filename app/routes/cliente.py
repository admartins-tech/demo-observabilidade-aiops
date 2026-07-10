import time

from fastapi import APIRouter

from aiops_service import analisar_incidente
from observability import (
    tracer,
    logger,
    requisicoes_counter,
    latencia_histogram,
    erros_counter,
    fluxo_degradado_counter,
)

router = APIRouter()


@router.get("/cliente/fluxo")
def fluxo_cliente(degradado: bool = False):
    inicio = time.time()

    with tracer.start_as_current_span("fluxo-cliente-telecom") as span:
        span.set_attribute("cliente.segmento", "telecom")
        span.set_attribute("fluxo.nome", "contratacao-plano")
        span.set_attribute("fluxo.degradado", degradado)

        logger.info("Iniciando fluxo crítico de contratação de plano")
        requisicoes_counter.add(1, {"endpoint": "/cliente/fluxo", "metodo": "GET"})

        with tracer.start_as_current_span("validar-cliente"):
            time.sleep(0.05)

        with tracer.start_as_current_span("consultar-elegibilidade"):
            time.sleep(0.08)

        with tracer.start_as_current_span("ativar-plano"):

            if degradado:
                time.sleep(0.6)

                latencia = (time.time() - inicio) * 1000

                fluxo_degradado_counter.add(
                    1,
                    {
                        "fluxo": "contratacao-plano",
                        "severidade": "warning",
                    },
                )

                erros_counter.add(
                    1,
                    {
                        "endpoint": "/cliente/fluxo",
                        "tipo": "degradacao-fluxo-cliente",
                    },
                )

                latencia_histogram.record(
                    latencia,
                    {"endpoint": "/cliente/fluxo"},
                )

                logger.error(
                    "AIOPS_SIGNAL: Degradação detectada no fluxo crítico."
                )

                contexto = {
                    "fluxo": "contratacao-plano",
                    "status": "degradado",
                    "latencia_ms": round(latencia, 2),
                    "erro_detectado": True,
                }

                analise = analisar_incidente(contexto)

                return {
                    "status": "degradado",
                    "fluxo": "contratacao-plano",
                    "latencia_ms": round(latencia, 2),
                    "analise_ia": analise,
                }

            time.sleep(0.08)

        latencia = (time.time() - inicio) * 1000

        latencia_histogram.record(
            latencia,
            {"endpoint": "/cliente/fluxo"},
        )

        return {
            "status": "ok",
            "fluxo": "contratacao-plano",
            "latencia_ms": round(latencia, 2),
        }