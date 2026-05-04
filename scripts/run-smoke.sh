#!/bin/sh
set -eu

ROOT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
COMPOSE_ENV_FILE="${COMPOSE_ENV_FILE:-$ROOT_DIR/env/dev/compose.env}"

docker compose --env-file "$COMPOSE_ENV_FILE" -f "$ROOT_DIR/compose.yaml" run --rm smoke
