# Deployment Overview

## Purpose

Describe how Fidel is deployed beyond local development.

## Platform Model

- Gateway API with NGINX Gateway Fabric
- Kustomize for base resources and overlays
- GitHub Actions for CI, image publication, and environment promotion
- Argo CD for cluster reconciliation and deployment health gates
- staging-only operator-managed data services
- production-only external database and cache

## Deployment Targets

- [staging.md](/l:/dev/Fidel/docs/deployment/staging.md)
- [production.md](/l:/dev/Fidel/docs/deployment/production.md)
- [gateway-api.md](/l:/dev/Fidel/docs/deployment/gateway-api.md)
- [data-services.md](/l:/dev/Fidel/docs/deployment/data-services.md)

## Repository Paths

- `argocd/`: Argo CD application definitions
- `k8s/base/`
- `k8s/components/gpu/`
- `k8s/components/hook-scripts/`
- `k8s/components/staging-data/`
- `k8s/overlays/staging/`
- `k8s/overlays/prod/`
- `k8s/overlays/*/config/`: committed non-secret overlay config
- `k8s/overlays/*/secrets.yaml`: current committed Secret manifests

## Branch Flow

- `master`: CI only
- `stag`: CI plus staging image publication and staging deployment
- `deploy`: CI plus production image publication and production deployment

## GitHub Actions Requirements

- protect `master`, `stag`, and `deploy` and require the `ci-status` check
- create a `staging` GitHub environment with `ARGOCD_SERVER`, `ARGOCD_AUTH_TOKEN`, and optional `ARGOCD_INSECURE`
- create a `production` GitHub environment with the same Argo CD secrets and required reviewers
- add `SUBMODULES_TOKEN` only if the default `GITHUB_TOKEN` cannot read the private submodules
- restrict the `staging` environment to the `stag` branch and the `production` environment to the `deploy` branch
