# Configuration

## Purpose

Document the main configuration surfaces in `fidel-stack`.

## Primary Files

- `env/dev/compose.env`: Compose interpolation for local ports and local data-service credentials
- `env/dev/api.env`: API runtime configuration for local development
- `env/dev/api.secrets.env`: local API secrets and connection strings
- `env/dev/inference.env`: inference runtime configuration for local development
- `env/dev/webui.env`: WebUI runtime configuration for local development
- `k8s/overlays/staging/config/*.env`: staging cluster ConfigMap inputs committed with the overlay
- `k8s/overlays/prod/config/*.env`: production cluster ConfigMap inputs committed with the overlay
- `k8s/overlays/staging/secrets.yaml` and `k8s/overlays/prod/secrets.yaml`: current committed Secret manifests

## Important Local Variables

| Variable | Purpose |
| --- | --- |
| `DATABASE_URL` | local API database connection |
| `REDIS_URL` | local cache and rate-limit store |
| `INFERENCE_BASE_URL` | internal API-to-inference URL |
| `MODEL_ID` | inference model directory |
| `TOKENIZER_PATH` | inference tokenizer path |
| `NEXT_PUBLIC_API_URL` | local browser-visible API URL override |

## Environment Ownership

- local: `env/dev/compose.env` plus the service-specific files in `env/dev/`
- staging: overlay-local config in `k8s/overlays/staging/`, with operator-managed Postgres and Redis
- production: overlay-local config in `k8s/overlays/prod/`, with external DB and Redis endpoints

## Notes

- `fidel-webui` defaults to same-origin `/api/v1` in deployed environments and uses `NEXT_PUBLIC_API_URL`
  only as a local-development override.
- production secrets in this repo are placeholders and must be replaced before use.
