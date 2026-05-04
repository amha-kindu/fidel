# Deployment Overview

## Purpose

Describe how Fidel is deployed beyond local development.

## Platform Model

- Gateway API with NGINX Gateway Fabric
- Kustomize for base resources and overlays
- staging-only operator-managed data services
- production-only external database and cache

## Deployment Targets

- [staging.md](/l:/dev/Fidel/docs/deployment/staging.md)
- [production.md](/l:/dev/Fidel/docs/deployment/production.md)
- [gateway-api.md](/l:/dev/Fidel/docs/deployment/gateway-api.md)
- [data-services.md](/l:/dev/Fidel/docs/deployment/data-services.md)

## Repository Paths

- `env/staging/` and `env/prod/`: deployment source-of-truth env files
- `k8s/base/`
- `k8s/components/gpu/`
- `k8s/components/staging-data/`
- `k8s/overlays/staging/`
- `k8s/overlays/prod/`
- `k8s/overlays/*/generated/`: overlay-local env copies produced by `make sync-k8s-env`
