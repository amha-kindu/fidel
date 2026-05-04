# Production Deployment

## Purpose

Document the production deployment shape for Fidel.

## What Production Deploys

- `fidel-webui`
- `fidel-api`
- `fidel-inference`

## External Dependencies

- Postgres
- Redis
- TLS secret for the public gateway listener

## Command

```bash
make deploy-prod
```

## Verification

- `make sync-k8s-env`
- `kubectl kustomize k8s/overlays/prod`
- no Postgres CRs render
- no Redis CRs render
- `Gateway` and `HTTPRoute` resources render with prod hostnames

## Notes

- production secrets in the repo are examples only
- Kustomize reads overlay-local files in `k8s/overlays/prod/generated/`, which are synchronized from `env/prod/`
- the production WebUI image must match the target public API URL if its upstream build embeds `NEXT_PUBLIC_*` values
