# Rollback

## Purpose

Describe the basic rollback model for Fidel deployments.

## Local

- stop the stack with `make down`
- revert config or image changes
- rerun `make dev`

## Kubernetes

- revert the applied overlay changes or image tags
- reapply the corrected overlay
- validate health and smoke behavior

## Important Note

Database rollbacks are separate from application rollbacks. Any migration rollback must be planned
with the underlying schema changes in mind.

