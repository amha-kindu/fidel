# Service Flow

## Purpose

Document the runtime request path for the Fidel product.

## User Chat Flow

1. A user loads `fidel-webui`.
2. The user authenticates against `fidel-api`.
3. The user submits a prompt from the chat interface.
4. `fidel-api` validates the user, loads history, and prepares the inference request.
5. `fidel-api` streams the request to `fidel-inference`.
6. `fidel-inference` returns OpenAI-style SSE chunks.
7. `fidel-api` forwards the stream and persists the resulting conversation state.
8. `fidel-webui` renders the stream incrementally.

## Supporting Flows

- Conversation history reads come from `fidel-api`, backed by Postgres and Redis.
- Health checks hit `fidel-api` and `fidel-inference` directly.
- `/v1/models` is exposed by `fidel-inference` for runtime verification.

## Failure Boundaries

- If Postgres is unavailable, auth and conversation persistence fail.
- If Redis is unavailable, caching and distributed rate limiting degrade or fail depending on config.
- If inference is unavailable, chat streaming fails while the rest of the app may remain reachable.

