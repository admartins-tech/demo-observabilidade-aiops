# Observabilidade com OpenTelemetry + Python

Exemplo completo de **traces, métricas e logs** instrumentados com OpenTelemetry,
coletados pelo **OTel Collector** e visualizados em **Grafana / Jaeger / Prometheus**.

---

## Arquitetura

![Diagrama de arquitetura](docs/arquitetura.png)

```
┌─────────────────┐   OTLP/gRPC    ┌──────────────────────┐
│  API Python      │ ─────────────► │  OTel Collector       │
│  (FastAPI)       │                │  otel-collector:4317  │
└─────────────────┘                └──────────┬───────────┘
                                              │
                          ┌───────────────────┼───────────────────┐
                          ▼                   ▼                   ▼
                   ┌────────────┐    ┌──────────────┐    ┌──────────────┐
                   │   Jaeger   │    │  Prometheus  │    │    Loki      │
                   │  (traces)  │    │  (métricas)  │    │   (logs)     │
                   └─────┬──────┘    └──────┬───────┘    └──────┬───────┘
                         │                  │                   │
                         └──────────────────▼───────────────────┘
                                      ┌──────────┐
                                      │ Grafana  │
                                      │ :3000    │
                                      └──────────┘
```

---

## Pré-requisitos

| Ferramenta | Versão mínima |
|------------|--------------|
| Docker     | 24+          |
| Docker Compose | v2+      |

---

## Como executar

```bash
# 1. Clone / entre na pasta
cd observabilidade

# 2. Suba toda a stack
docker compose up --build

# 3. Aguarde todos os serviços ficarem saudáveis (~30 s)
docker compose ps
```

---

## Endpoints da API

| Método | URL | Descrição |
|--------|-----|-----------|
| GET | http://localhost:8000/ | Raiz |
| GET | http://localhost:8000/saude | Health-check |
| GET | http://localhost:8000/pedido/{id} | Processa pedido com trace + métrica + log |
| GET | http://localhost:8000/carga?quantidade=20 | Gera carga para popular dashboards |
| GET | http://localhost:8000/docs | Swagger UI interativo |

---

## Gerando dados de exemplo

```bash
# Processar alguns pedidos
for i in $(seq 1 20); do curl -s http://localhost:8000/pedido/$i; done

# Gerar carga maior de uma vez
curl "http://localhost:8000/carga?quantidade=50"
```

---

## UIs de visualização

| Serviço | URL | Usuário / Senha |
|---------|-----|----------------|
| Grafana | http://localhost:3000 | anônimo (sem login) |
| Jaeger  | http://localhost:16686 | — |
| Prometheus | http://localhost:9090 | — |
| OTel zPages | http://localhost:55679/debug/tracez | — |
| OTel Health | http://localhost:13133 | — |

---

## Estrutura do projeto

```
observabilidade/
├── app/
│   ├── main.py                   # Aplicação FastAPI instrumentada
│   ├── requirements.txt          # Dependências Python
│   └── Dockerfile
├── grafana/
│   └── provisioning/
│       ├── datasources/
│       │   └── datasources.yaml  # Prometheus + Jaeger + Loki
│       └── dashboards/
│           ├── dashboards.yaml   # Provisionamento automático
│           └── api-overview.json # Dashboard pré-configurado
├── otel-collector-config.yaml    # Pipeline do coletor
├── prometheus.yaml               # Scrape config
└── docker-compose.yaml           # Stack completa
```

---

## Sinais instrumentados

### Traces
- `processar-pedido` — span raiz com child spans:
  - `validar-pedido`
  - `persistir-pedido`
  - `notificar-cliente`
- `gerar-carga` com N operações filhas

### Métricas
| Nome | Tipo | Descrição |
|------|------|-----------|
| `api.requisicoes.total` | Counter | Total de requisições por endpoint |
| `api.latencia.ms` | Histogram | Latência em ms (p50, p95, p99) |
| `api.erros.total` | Counter | Erros por endpoint e tipo |

### Logs
Logs estruturados enviados via OTLP ao Collector e armazenados no Loki.

---

## Parando a stack

```bash
docker compose down -v   # -v remove os volumes (dados do Prometheus e Grafana)
```
