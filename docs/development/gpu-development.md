# GPU Development

## Purpose

Document the local GPU path for running Fidel inference with CUDA.

## Prerequisites

- NVIDIA GPU
- Docker Desktop or Docker Engine with GPU runtime support
- a compatible host driver/runtime setup

## Workflow

Use:

```bash
make dev-gpu
```

PowerShell:

```powershell
powershell -ExecutionPolicy Bypass -File scripts/dev-gpu.ps1
```

## What Changes

- Compose applies `compose.gpu.yaml`
- `fidel-inference` builds from `Dockerfile.cuda`
- GPU resources are requested for the inference service

## Verification

- `docker compose -f compose.yaml -f compose.gpu.yaml config` resolves correctly
- inference starts successfully
- the standard smoke suite still passes

## Common Failure Modes

- Docker cannot expose GPU devices
- CUDA image builds but runtime libraries are missing
- the host driver version is incompatible with the image stack

