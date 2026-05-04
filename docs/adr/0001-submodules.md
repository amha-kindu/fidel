# ADR 0001: Use Git Submodules As The Integration Shape

## Status

Accepted

## Context

Fidel already existed as four separate repositories with independent concerns and history.

## Decision

Use git submodules in `fidel-stack` so the stack repo can pin compatible revisions of:

- `fidel-gpt`
- `fidel-inference`
- `fidel-api`
- `fidel-webui`

## Consequences

- the stack repo becomes the integration root
- upstream repos remain independently maintainable
- bootstrap must initialize submodules correctly

