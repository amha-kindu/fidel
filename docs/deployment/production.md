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

- `kubectl kustomize k8s/overlays/prod`
- no Postgres CRs render
- no Redis CRs render
- `Gateway` and `HTTPRoute` resources render with prod hostnames
- production PostSync verification Job renders

## Notes

- production secrets in the repo are examples only
- Kustomize reads committed overlay-local files in `k8s/overlays/prod/config/` plus `secrets.yaml`
- Argo CD should track `argocd/prod-application.yaml`, which targets the `deploy` branch
- pushes to `deploy` run CI first, then publish images when needed, then sync production and wait for the PostSync verification Job
