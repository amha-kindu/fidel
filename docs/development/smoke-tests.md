# Smoke Tests

## Purpose

Describe the end-to-end smoke validation included in `fidel-stack`.

## Entry Points

- `make smoke`
- `scripts/run-smoke.sh`
- `scripts/run-smoke.ps1`
- Compose `smoke` service using `tests/smoke/Dockerfile`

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
- [tests/smoke/Dockerfile](/l:/dev/Fidel/tests/smoke/Dockerfile)

## When To Run

- after changing local orchestration
- after changing env wiring
- after changing deployment manifests that affect runtime behavior
- before promoting images or overlays
