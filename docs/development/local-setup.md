# Local Setup

## Purpose

Provide the default local path for running Fidel as a full product stack.

## Prerequisites

- Docker with Compose v2
- Git with submodules
- GNU Make

Optional on Windows:

- PowerShell for the provided `.ps1` scripts

## Setup Steps

1. Clone the repository.
2. Run `make bootstrap`.
3. Review `env/dev/compose.env`, `env/dev/api.env`, `env/dev/api.secrets.env`, `env/dev/inference.env`, and `env/dev/webui.env`.
4. Run `make dev`.

PowerShell equivalents:

```powershell
powershell -ExecutionPolicy Bypass -File scripts/bootstrap.ps1
powershell -ExecutionPolicy Bypass -File scripts/dev.ps1
```

## What `make dev` Does

- initializes submodules
- syncs model and tokenizer artifacts
- builds the local images
- starts Postgres, Redis, inference, API, and WebUI
- waits for readiness
- runs the stack smoke suite

## Verification

- WebUI loads on `http://localhost:3000`
- API health responds on `http://localhost:8000/health`
- inference health responds on `http://localhost:7890/health`
- `make smoke` passes

## Related Docs

- [configuration.md](/l:/dev/Fidel/docs/development/configuration.md)
- [smoke-tests.md](/l:/dev/Fidel/docs/development/smoke-tests.md)
- [gpu-development.md](/l:/dev/Fidel/docs/development/gpu-development.md)
