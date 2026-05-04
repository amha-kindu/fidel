# Environments

## Purpose

Explain how Fidel differs across local development, staging, and production.

## Local Development

- orchestrated with Docker Compose
- includes in-stack Postgres and Redis
- supports CPU by default and optional GPU execution
- optimized for fast iteration and smoke validation

## Staging

- orchestrated with Kubernetes
- exposed through Gateway API with NGINX Gateway Fabric
- deploys operator-managed Postgres via CloudNativePG
- deploys operator-managed Redis via OT-CONTAINER-KIT Redis Operator
- intended for realistic integration validation before production

## Production

- orchestrated with Kubernetes
- exposed through Gateway API with NGINX Gateway Fabric
- deploys only application workloads
- depends on external Postgres and Redis
- intended for stable, externally managed data services

## Design Intention

The service contracts remain constant across all environments. The main differences are:

- how the services are orchestrated
- whether database and cache are in-cluster or external
- whether inference uses CPU or GPU capacity

