# Architecture Overview

## Purpose

Describe Fidel as a complete product and explain how the four upstream repositories cooperate at
runtime.

## Audience

- developers new to Fidel
- operators deploying or debugging the stack
- maintainers reviewing system boundaries

## Product Shape

Fidel is built from four cooperating projects:

- `fidel-gpt`: the model and tokenizer source
- `fidel-inference`: the OpenAI-compatible inference runtime
- `fidel-api`: the authenticated application backend
- `fidel-webui`: the browser-facing product experience

`fidel-stack` turns those projects into one runnable system by supplying:

- Docker Compose for local development
- Kubernetes manifests for staging and prod
- environment templates
- artifact sync
- end-to-end smoke validation

## Runtime Topology

```text
Browser
  -> fidel-webui
  -> fidel-api
  -> fidel-inference

fidel-api
  -> Postgres
  -> Redis

fidel-inference
  -> synced model and tokenizer artifacts
```

## Core Boundaries

- `fidel-webui` owns user interaction and client-side chat flow.
- `fidel-api` owns auth, persistence, chat orchestration, and SSE forwarding.
- `fidel-inference` owns model loading and completion generation.
- `fidel-gpt` owns training and long-term model/tokenizer provenance.

## Related Docs

- [service-flow.md](/l:/dev/Fidel/docs/architecture/service-flow.md)
- [environments.md](/l:/dev/Fidel/docs/architecture/environments.md)

