#!/bin/sh
set -eu

ROOT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
COMPOSE_ENV_FILE="${COMPOSE_ENV_FILE:-$ROOT_DIR/env/dev/compose.env}"

if [ -f "$COMPOSE_ENV_FILE" ]; then
  set -a
  # shellcheck disable=SC1090
  . "$COMPOSE_ENV_FILE"
  set +a
fi

STACK_API_URL=${STACK_API_URL:-http://127.0.0.1:${API_PORT:-8000}}
STACK_INFERENCE_URL=${STACK_INFERENCE_URL:-http://127.0.0.1:${INFERENCE_PORT:-7890}}
STACK_WEBUI_URL=${STACK_WEBUI_URL:-http://127.0.0.1:${WEBUI_PORT:-3000}}

STACK_API_URL="$STACK_API_URL" \
STACK_INFERENCE_URL="$STACK_INFERENCE_URL" \
STACK_WEBUI_URL="$STACK_WEBUI_URL" \
python - <<'PY'
import os
import time
import urllib.request

targets = {
    "api": f"{os.environ['STACK_API_URL']}/health",
    "inference": f"{os.environ['STACK_INFERENCE_URL']}/health",
    "webui": os.environ["STACK_WEBUI_URL"],
}

deadline = time.time() + 300

while time.time() < deadline:
    pending = []
    for name, url in targets.items():
        try:
            with urllib.request.urlopen(url, timeout=5) as response:
                if response.status < 400:
                    continue
        except Exception:
            pending.append(name)
    if not pending:
        print("All services are healthy.")
        raise SystemExit(0)
    time.sleep(5)

raise SystemExit(f"Timed out waiting for services: {', '.join(pending)}")
PY
