# Troubleshooting

## Purpose

Provide first-line operational checks for common Fidel stack failures.

## Common Issues

### Submodule bootstrap fails

- confirm the remote commit exists
- run `git submodule update --init --recursive`
- verify the submodule URL in `.gitmodules`

### API health fails

- check Postgres connectivity
- check Redis connectivity
- confirm `INFERENCE_BASE_URL` is reachable

### WebUI loads but chat fails

- confirm the browser is reaching `/api/v1` or the local `NEXT_PUBLIC_API_URL` override
- confirm API auth endpoints work
- confirm API-to-inference routing works

### Smoke suite fails

- run the individual services and inspect logs
- check `tests/smoke/smoke.py`
- verify auth, health, and SSE endpoints manually

## Useful Commands

```bash
docker compose -f compose.yaml logs -f
kubectl kustomize k8s/overlays/staging
kubectl kustomize k8s/overlays/prod
```
