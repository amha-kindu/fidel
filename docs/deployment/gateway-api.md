# Gateway API

## Purpose

Describe how Fidel exposes traffic in Kubernetes.

## Components

- `Gateway`
- `HTTPRoute` for API paths
- `HTTPRoute` for web traffic

## Implementation

- base resources live in `k8s/base/`
- staging and prod patch hostnames and TLS secret references
- NGINX Gateway Fabric is assumed to provide the `GatewayClass`

## Traffic Model

- API traffic routes to `fidel-api`
- general web traffic routes to `fidel-webui`
- `fidel-inference` remains cluster-internal

## Verification

- inspect `k8s/base/gateway.yaml`
- inspect `k8s/base/httproute-api.yaml`
- inspect `k8s/base/httproute-webui.yaml`

