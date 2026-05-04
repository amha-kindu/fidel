# ADR 0003: Use CloudNativePG And OT-CONTAINER-KIT Redis Operator In Staging

## Status

Accepted

## Context

Staging needed realistic in-cluster data services without making production depend on in-cluster
database and cache ownership.

## Decision

- use CloudNativePG for staging Postgres
- use OT-CONTAINER-KIT Redis Operator for staging Redis
- treat production Postgres and Redis as external dependencies

## Consequences

- staging is self-contained
- production stays compatible with externally managed data platforms
- stack manifests must clearly separate staging and prod behavior
