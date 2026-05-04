# Configuration

## Purpose

Document the main configuration surfaces in `fidel-stack`.

## Primary Files

- `env/dev/compose.env`: Compose interpolation for local ports and local data-service credentials
- `env/dev/api.env`: API runtime configuration for local development
- `env/dev/api.secrets.env`: local API secrets and connection strings
- `env/dev/inference.env`: inference runtime configuration for local development
- `env/dev/webui.env`: WebUI runtime configuration for local development
- `env/staging/*.env`: staging runtime configuration and placeholder secrets used by Kustomize generators
- `env/prod/*.env`: production runtime configuration and placeholder secrets used by Kustomize generators
- `env/staging/platform.env` and `env/prod/platform.env`: Gateway API host and TLS settings for cluster overlays

## Important Local Variables

| Variable | Purpose |
| --- | --- |
| `DATABASE_URL` | local API database connection |
| `REDIS_URL` | local cache and rate-limit store |
| `INFERENCE_BASE_URL` | internal API-to-inference URL |
| `MODEL_ID` | inference model directory |
| `TOKENIZER_PATH` | inference tokenizer path |
| `NEXT_PUBLIC_API_URL` | browser-visible API URL |

## Environment Ownership

- local: `env/dev/compose.env` plus the service-specific files in `env/dev/`
- staging: Kustomize generators fed from `env/staging/`, with operator-managed Postgres and Redis
- production: Kustomize generators fed from `env/prod/`, with external DB and Redis endpoints

## Notes

- `fidel-webui` may require environment-specific build-time `NEXT_PUBLIC_*` values depending on its upstream Dockerfile.
- production secrets in this repo are placeholders and must be replaced before use.
