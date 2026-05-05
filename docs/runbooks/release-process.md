# Release Process

## Purpose

Define a lightweight release path for Fidel stack changes.

## Recommended Flow

1. Merge to `master` for CI-only validation.
2. Promote a validated change to `stag`.
3. Let the successful `stag` CI run publish images for the exact tested commit and sync staging.
4. Review staging behavior and PostSync smoke results.
5. Promote the approved change to `deploy`.
6. Let the successful `deploy` CI run publish images for the exact tested commit and sync production.
7. Confirm the production PostSync verification hook passes.

## Release Inputs

- updated submodule revisions when needed
- stack manifest changes
- config changes
- digest promotions in the staging and production overlays

## GitHub Requirements

- `staging` environment secrets: `ARGOCD_SERVER`, `ARGOCD_AUTH_TOKEN`, optional `ARGOCD_INSECURE`
- `production` environment secrets: `ARGOCD_SERVER`, `ARGOCD_AUTH_TOKEN`, optional `ARGOCD_INSECURE`
- optional repository secret: `SUBMODULES_TOKEN` for private submodule checkout when `GITHUB_TOKEN` is insufficient
- protected branches: `master`, `stag`, and `deploy`, each requiring `ci-status`
