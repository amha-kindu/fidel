<div align="center">
  <h1>Fidel</h1>
  <p><strong>End-to-end Amharic conversational AI product with a dedicated model, real-time API, and user-facing web experience</strong></p>
  <p>
    A custom Amharic language model, OpenAI-compatible inference serving, authenticated chat APIs,
    streaming conversations, and a polished web interface brought together into a single runnable product.
  </p>
  <p>
    <img src="https://img.shields.io/badge/Model-Amharic_GPT-111111" alt="Amharic GPT">
    <img src="https://img.shields.io/badge/Frontend-Next.js-111111?logo=nextdotjs&logoColor=white" alt="Next.js">
    <img src="https://img.shields.io/badge/API-FastAPI-009688?logo=fastapi&logoColor=white" alt="FastAPI">
    <img src="https://img.shields.io/badge/Inference-OpenAI_Compatible-C2410C" alt="OpenAI Compatible">
    <img src="https://img.shields.io/badge/Streaming-SSE-111111" alt="SSE">
    <img src="https://img.shields.io/badge/Compose-Local_Development-2496ED?logo=docker&logoColor=white" alt="Docker Compose">
    <img src="https://img.shields.io/badge/Kubernetes-Staging_%26_Prod-326CE5?logo=kubernetes&logoColor=white" alt="Kubernetes">
  </p>
</div>

## Overview

Fidel is a complete conversational application built around an Amharic-focused language model and a
production-shaped application stack. It combines:

- a dedicated Amharic model and tokenizer workflow
- an OpenAI-compatible inference layer for real-time completions
- an authenticated backend for users, conversations, and chat persistence
- a browser-based web interface for chat, history, and streaming responses

This repository is the entry point that turns those four existing projects into one product. A
developer or operator should be able to clone this repo, start the stack, and validate the full
experience from the web UI down to model inference.

## Documentation

Detailed product, development, and deployment documentation lives in
[docs/README.md](/l:/dev/Fidel/docs/README.md).

- Architecture:
  [docs/architecture/overview.md](/l:/dev/Fidel/docs/architecture/overview.md)
- Local development:
  [docs/development/local-setup.md](/l:/dev/Fidel/docs/development/local-setup.md)
- Deployment:
  [docs/deployment/overview.md](/l:/dev/Fidel/docs/deployment/overview.md)
- Runbooks:
  [docs/runbooks/troubleshooting.md](/l:/dev/Fidel/docs/runbooks/troubleshooting.md)
- Architecture decisions:
  [docs/adr/0001-submodules.md](/l:/dev/Fidel/docs/adr/0001-submodules.md)

## What Fidel Includes

| Project | Role In Fidel |
| --- | --- |
| `fidel-gpt` | The custom Amharic model and tokenizer source used to power Fidel |
| `fidel-inference` | The inference runtime exposing `/v1/models` and `/v1/chat/completions` |
| `fidel-api` | The authenticated backend for users, conversations, storage, and SSE forwarding |
| `fidel-webui` | The user-facing chat application for browsing, streaming, and interacting with Fidel |
| `fidel-stack` | The unified local/deployment layer that makes the whole product runnable and testable |

## Product Experience

Fidel is designed to feel like a complete chat product rather than a collection of isolated services.
At runtime, the experience is simple:

1. A user signs in through the web interface.
2. The WebUI sends authenticated chat requests to `fidel-api`.
3. The API persists conversations, handles rate limits, and streams responses.
4. The API forwards model requests to `fidel-inference`.
5. `fidel-inference` serves completions from the Fidel model stack backed by artifacts sourced from `fidel-gpt`.

That service flow remains stable across local development, staging, and production.

## Stack At A Glance

| Layer | Technology |
| --- | --- |
| Model Source | `fidel-gpt`, custom Amharic tokenizer and checkpoint workflow |
| Inference | FastAPI, Gunicorn, PyTorch, OpenAI-compatible contract |
| Application API | FastAPI, Postgres, Redis, SSE streaming |
| Web Client | Next.js, React, Tailwind CSS |
| Local Orchestration | Docker Compose |
| Cluster Orchestration | Kubernetes, Gateway API, NGINX Gateway Fabric |
| Delivery | GitHub Actions, GHCR, Argo CD |
| Staging Data Services | CloudNativePG, OT-CONTAINER-KIT Redis Operator |

## Quick Start

### Prerequisites

- Docker with Compose v2
- Git with submodule support
- GNU Make
- For cluster deployment:
  - `kubectl`
  - a Kubernetes cluster with Gateway API support

PowerShell equivalents are included for the main local workflows:

- `scripts/bootstrap.ps1`
- `scripts/dev.ps1`
- `scripts/dev-gpu.ps1`

### Bootstrap

```bash
git clone <repo-url>
cd fidel-stack
make bootstrap
```

This initializes the submodules and prepares the local artifact directories.

### Run Fidel Locally

```bash
make dev
```

Optional GPU path:

```bash
make dev-gpu
```

These workflows:

1. sync model and tokenizer assets into `artifacts/`
2. build the local service images
3. start Postgres, Redis, inference, API, and WebUI
4. wait for readiness
5. run an end-to-end smoke suite against the live stack

Default local endpoints:

- WebUI: `http://localhost:3000`
- API: `http://localhost:8000`
- Swagger UI: `http://localhost:8000/docs`
- Inference: `http://localhost:7890`

## Environment Setup

The repo keeps environment setup intentionally straightforward:

- `env/dev/compose.env` drives Compose interpolation such as ports and local Postgres credentials
- `env/dev/api.env`, `env/dev/api.secrets.env`, `env/dev/inference.env`, and `env/dev/webui.env` define local runtime settings
- `k8s/overlays/staging/config/*.env` is the staging source of truth for committed non-secret cluster config
- `k8s/overlays/prod/config/*.env` is the production source of truth for committed non-secret cluster config
- `k8s/overlays/staging/secrets.yaml` and `k8s/overlays/prod/secrets.yaml` hold the current cluster Secret manifests until SOPS is enabled

Important local variables:

| Variable | Purpose |
| --- | --- |
| `API_PORT` | host port published for the local API container |
| `DATABASE_URL` | API database connection for local Postgres |
| `REDIS_URL` | API cache and rate-limit backend |
| `INFERENCE_BASE_URL` | API-to-inference internal URL |
| `MODEL_ID` | Fidel model directory served by inference |
| `TOKENIZER_PATH` | Fidel tokenizer path served by inference |
| `NEXT_PUBLIC_API_URL` | Optional local override for the WebUI API base URL |

## Model Assets

Fidel's runtime artifacts are staged into:

```text
artifacts/
  models/
  tokenizers/
```

The current repositories expose those assets in two places:

- tokenizer files are already present in `fidel-gpt`
- the checked-in serving checkpoint currently lives in `fidel-inference`

`make sync-assets` consolidates that into one runtime layout so local development and deployments
mount a predictable artifact structure.

## Deployment

### Staging

Staging deploys the full Fidel application plus operator-managed data services:

- `fidel-webui`
- `fidel-api`
- `fidel-inference`
- CloudNativePG Postgres
- OT-CONTAINER-KIT Redis

```bash
make deploy-staging
```

The overlay reads committed config and Secret manifests directly from `k8s/overlays/staging/`.
The GitOps path is to apply [argocd/staging-application.yaml](/l:/dev/Fidel/argocd/staging-application.yaml)
once, then let successful pushes to `stag` run CI, update image digests when needed, and let Argo CD
reconcile the environment.

### Production

Production deploys the Fidel application workloads only:

- `fidel-webui`
- `fidel-api`
- `fidel-inference`

Postgres and Redis are treated as external production dependencies and must be supplied through
production secrets/config before deployment.

```bash
make deploy-prod
```

The overlay reads committed config and Secret manifests directly from `k8s/overlays/prod/`.
The GitOps path is to apply [argocd/prod-application.yaml](/l:/dev/Fidel/argocd/prod-application.yaml)
once, then let successful pushes to `deploy` run CI, update image digests when needed, and let Argo CD
reconcile the environment.

### Cluster Prerequisites

This repo assumes the cluster already has:

- NGINX Gateway Fabric with a `GatewayClass`
- CloudNativePG installed
- OT-CONTAINER-KIT Redis Operator installed

The repository manages Fidel resources and operator custom resources, not controller installation.

## Testing

The root smoke suite validates the product end-to-end rather than only testing individual services
in isolation.

Covered scenarios:

- API health
- inference health and `/v1/models`
- WebUI availability
- user registration and login
- authenticated `/users/me`
- live `/api/v1/chats/stream` SSE behavior

Run it directly:

```bash
make smoke
```

## Repository Layout

```text
.
|-- artifacts/                 # synced runtime model and tokenizer assets
|-- argocd/                    # Argo CD application definitions for staging and production
|-- docs/                      # architecture, development, deployment, and runbook docs
|-- env/                       # local development environment files
|-- k8s/                       # base manifests, components, and overlays
|-- scripts/                   # bootstrap, asset sync, smoke, and readiness helpers
|-- tests/smoke/               # smoke test image and end-to-end validation suite
|-- compose.yaml               # local CPU orchestration
|-- compose.gpu.yaml           # local GPU override
|-- Makefile                   # root workflow entry point
|-- fidel-api/                 # submodule
|-- fidel-gpt/                 # submodule
|-- fidel-inference/           # submodule
`-- fidel-webui/               # submodule
```

## Key Files

| File | Purpose |
| --- | --- |
| `Makefile` | one-command workflow entry point for local and deployment tasks |
| `argocd/` | Argo CD application definitions tracked in Git |
| `compose.yaml` | primary local Fidel stack definition |
| `compose.gpu.yaml` | local GPU override for inference |
| `tests/smoke/smoke.py` | self-contained product smoke runner |
| `tests/smoke/Dockerfile` | smoke-runner image used by Compose |
| `k8s/base/gateway.yaml` | Gateway API entrypoint for cluster traffic |
| `k8s/components/staging-data/postgres-cluster.yaml` | staging Postgres definition |
| `k8s/components/staging-data/redis.yaml` | staging Redis definition |

## Production Notes

- Fidel preserves the current service contracts across all environments.
- Only `fidel-webui` and `fidel-api` are exposed through Gateway API; inference stays internal.
- The WebUI container is assumed to be built from `fidel-webui/Dockerfile`.
- The deployed WebUI now defaults to same-origin `/api/v1`, so the same frontend image can move
  from staging to production unchanged.
