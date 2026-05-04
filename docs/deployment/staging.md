# Staging Deployment

## Purpose

Document the staging deployment shape for Fidel.

## What Staging Deploys

- `fidel-webui`
- `fidel-api`
- `fidel-inference`
- CloudNativePG `Cluster`
- OT-CONTAINER-KIT `Redis`

## Command

```bash
make deploy-staging
```

## Prerequisites

- Kubernetes cluster access
- NGINX Gateway Fabric installed
- CloudNativePG installed
- OT-CONTAINER-KIT Redis Operator installed

## Verification

- `make sync-k8s-env`
- `kubectl kustomize k8s/overlays/staging`
- staging `Gateway` and `HTTPRoute` resources render
- staging data CRs render

## Notes

- staging uses in-cluster database and cache services
- Kustomize reads overlay-local files in `k8s/overlays/staging/generated/`, which are synchronized from `env/staging/`
- the overlay contains placeholder hostnames and secrets that should be replaced for real use
