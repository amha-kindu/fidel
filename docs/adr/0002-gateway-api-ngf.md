# ADR 0002: Use Gateway API With NGINX Gateway Fabric

## Status

Accepted

## Context

The cluster ingress layer needed to align with Gateway API rather than a traditional Ingress-only
configuration.

## Decision

Use Gateway API resources backed by NGINX Gateway Fabric.

## Consequences

- route configuration is expressed with `Gateway` and `HTTPRoute`
- controller installation is treated as a cluster prerequisite
- staging and prod overlays patch hostnames and TLS references

