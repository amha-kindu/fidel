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

- `kubectl kustomize k8s/overlays/staging`
- staging `Gateway` and `HTTPRoute` resources render
- staging data CRs render
- staging PostSync smoke Job renders

## Notes

- staging uses in-cluster database and cache services
- Kustomize reads committed overlay-local files in `k8s/overlays/staging/config/` plus `secrets.yaml`
- Argo CD should track `argocd/staging-application.yaml`, which targets the `stag` branch
- pushes to `stag` run CI first, then publish images when needed, then sync staging and wait for the PostSync smoke Job
- the overlay contains placeholder hostnames and secrets that should be replaced for real use
