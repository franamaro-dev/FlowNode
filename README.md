<div align="center">

# FlowNode

**High-throughput distributed task engine — Celery + Redis + asyncio.**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-blue?logo=python&logoColor=white)](https://www.python.org/)
[![Celery](https://img.shields.io/badge/Celery-37814A?logo=celery&logoColor=white)](https://docs.celeryq.dev/)
[![Redis](https://img.shields.io/badge/Redis-DC382D?logo=redis&logoColor=white)](https://redis.io/)
[![Docker](https://img.shields.io/badge/Docker-2496ED?logo=docker&logoColor=white)](https://www.docker.com/)
[![CI](https://github.com/franamaro-dev/FlowNode/actions/workflows/ci.yml/badge.svg)](https://github.com/franamaro-dev/FlowNode/actions)

</div>

---

## What it solves

When a single Python process is no longer enough — long-running jobs, scheduled tasks, fan-out workloads — FlowNode shows how to wire a clean Celery + Redis topology that scales horizontally without coupling business logic to the broker.

It's the reference setup I reach for whenever I need **background processing** behind an API: webhook fan-out, ETL batches, scheduled reports, retry-on-failure pipelines.

---

## Architecture

```mermaid
flowchart LR
    Producer[API / Producer] -->|enqueue| Broker[(Redis Broker)]
    Broker --> Worker1[Worker 1]
    Broker --> Worker2[Worker 2]
    Broker --> WorkerN[Worker N ...]
    Worker1 --> Result[(Redis Result Backend)]
    Worker2 --> Result
    WorkerN --> Result
    Beat[Celery Beat] -->|schedule| Broker

    style Broker fill:#DC382D,color:#fff
    style Result fill:#DC382D,color:#fff
    style Worker1 fill:#37814A,color:#fff
    style Worker2 fill:#37814A,color:#fff
    style WorkerN fill:#37814A,color:#fff
```

---

## Features

- **Multi-worker scaling**: spin up N workers via `docker compose --scale worker=N`
- **Scheduled jobs**: Celery Beat for cron-like recurring tasks
- **Retries with exponential backoff**: declarative `autoretry_for` + `retry_backoff`
- **Task chains and groups**: orchestrate dependent tasks
- **asyncio compatibility**: async-ready task entrypoints
- **Result inspection**: Redis result backend with TTL
- **Containerized**: full stack with `docker compose up`

---

## Quickstart

```bash
git clone https://github.com/franamaro-dev/FlowNode.git
cd FlowNode
docker compose up --build
```

Submit a sample task:

```bash
docker compose exec api python -c "from app.tasks import sample; sample.delay('hello')"
```

Inspect logs:

```bash
docker compose logs -f worker
```

---

## Tech stack

| Concern | Tool |
|---------|------|
| Task queue | Celery 5 |
| Broker / Result | Redis 7 |
| API producer | FastAPI |
| Async | asyncio |
| Container | Docker + docker-compose |
| Testing | pytest, `celery.contrib.testing` |

---

## Project structure

```
.
├── app/
│   ├── tasks/         # Celery task definitions
│   ├── api/           # FastAPI producer endpoints
│   ├── celery_app.py  # Celery app factory
│   └── config.py
├── docker-compose.yml # api + worker + redis + beat
├── Dockerfile
└── requirements.txt
```

---

## Roadmap

- [ ] Flower dashboard integration
- [ ] Prometheus metrics exporter
- [ ] Dead-letter queue handler
- [ ] Distributed tracing with OpenTelemetry
- [ ] Kubernetes manifests (Deployment + HPA)

---

## License

[MIT](LICENSE) © Francisco Amaro Prieto

---

<div align="center">

Built by [Francisco Amaro](https://github.com/franamaro-dev) — Backend Engineer & SOC L1 Analyst
[LinkedIn](https://linkedin.com/in/franamaro) · [Email](mailto:franamaroprieto@gmail.com)

</div>
