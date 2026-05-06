# Smoke Tests

## Purpose

Describe the end-to-end smoke validation included in `fidel-stack`.

## Entry Points

- `make smoke`
- `scripts/run-smoke.sh`
- `scripts/run-smoke.ps1`
- Compose `smoke` service using `tests/smoke/Dockerfile`
- Argo CD PostSync/verify jobs using `k8s/components/hook-scripts/smoke.py`

## What Is Validated

- API health
- inference health
- `/v1/models`
- WebUI availability
- user registration
- login
- `/users/me`
- chat streaming over SSE

## Files

- [tests/smoke/smoke.py](/l:/dev/Fidel/tests/smoke/smoke.py)
- [tests/smoke/smoke_runner.py](/l:/dev/Fidel/tests/smoke/smoke_runner.py)
- [tests/smoke/Dockerfile](/l:/dev/Fidel/tests/smoke/Dockerfile)
- [k8s/components/hook-scripts/smoke.py](/l:/dev/Fidel/k8s/components/hook-scripts/smoke.py)

## When To Run

- after changing local orchestration
- after changing env wiring
- after changing deployment manifests that affect runtime behavior
- before promoting images or overlays
