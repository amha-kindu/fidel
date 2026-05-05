from __future__ import annotations

import json
import os
import time
import urllib.request
import uuid


def env(name: str, default: str) -> str:
    return os.getenv(name, default).rstrip("/")


API_URL = env("STACK_API_URL", "http://127.0.0.1:8000")
INFERENCE_URL = env("STACK_INFERENCE_URL", "http://127.0.0.1:7890")
WEBUI_URL = env("STACK_WEBUI_URL", "http://127.0.0.1:3000")
SMOKE_PROFILE = env("STACK_SMOKE_PROFILE", "full").lower()


def request_json(method: str, url: str, payload: dict | None = None, headers: dict | None = None):
    body = None
    request_headers = headers.copy() if headers else {}
    if payload is not None:
        body = json.dumps(payload).encode("utf-8")
        request_headers.setdefault("Content-Type", "application/json")

    request = urllib.request.Request(url, data=body, method=method, headers=request_headers)
    with urllib.request.urlopen(request, timeout=30) as response:
        return response.status, response.headers, json.loads(response.read().decode("utf-8"))


def request_text(url: str):
    with urllib.request.urlopen(url, timeout=30) as response:
        return response.status, response.read().decode("utf-8")


def wait_for(urls: list[str], timeout_seconds: int = 180) -> None:
    deadline = time.time() + timeout_seconds
    while time.time() < deadline:
        ready = True
        for url in urls:
            try:
                with urllib.request.urlopen(url, timeout=5) as response:
                    if response.status >= 400:
                        ready = False
                        break
            except Exception:
                ready = False
                break
        if ready:
            return
        time.sleep(3)
    raise RuntimeError("Timed out waiting for stack services")


def check_health() -> None:
    status, payload = request_text(f"{API_URL}/health")
    assert status == 200, "API healthcheck failed"
    assert '"status":"ok"' in payload or '"status": "ok"' in payload

    status, payload = request_text(f"{INFERENCE_URL}/health")
    assert status == 200, "Inference healthcheck failed"
    assert '"status":"ok"' in payload or '"status": "ok"' in payload


def check_models() -> None:
    status, _, payload = request_json("GET", f"{INFERENCE_URL}/v1/models")
    assert status == 200, "Inference models endpoint failed"
    assert payload["object"] == "list"
    assert payload["data"], "Inference models list was empty"


def check_webui() -> None:
    status, payload = request_text(WEBUI_URL)
    assert status == 200, "WebUI homepage failed"
    assert "html" in payload.lower()


def register_and_login() -> str:
    email = f"smoke-{uuid.uuid4()}@example.com"
    password = "secret123"

    status, _, _ = request_json(
        "POST",
        f"{API_URL}/api/v1/auth/register",
        payload={"email": email, "password": password},
    )
    assert status == 201, "Registration failed"

    status, _, payload = request_json(
        "POST",
        f"{API_URL}/api/v1/auth/login",
        payload={"email": email, "password": password},
    )
    assert status == 200, "Login failed"
    return payload["access_token"]


def check_authenticated_api(token: str) -> None:
    status, _, payload = request_json(
        "GET",
        f"{API_URL}/api/v1/users/me",
        headers={"Authorization": f"Bearer {token}"},
    )
    assert status == 200, "/users/me failed"
    assert payload["email"].startswith("smoke-")


def check_chat_stream(token: str) -> None:
    request = urllib.request.Request(
        f"{API_URL}/api/v1/chats/stream",
        data=json.dumps({"message": "Selam", "max_history": 5}).encode("utf-8"),
        method="POST",
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "Accept": "text/event-stream",
        },
    )

    with urllib.request.urlopen(request, timeout=120) as response:
        assert response.status == 200, "Chat stream failed"
        assert response.headers["x-conversation-id"], "Missing x-conversation-id header"

        payloads: list[object] = []
        for raw_line in response:
            line = raw_line.decode("utf-8").strip()
            if not line.startswith("data: "):
                continue
            body = line.removeprefix("data: ")
            if body == "[DONE]":
                payloads.append(body)
                continue
            payloads.append(json.loads(body))

    assert payloads, "No SSE events were returned"
    assert payloads[-1] == "[DONE]", "Missing [DONE] sentinel"
    assert any(
        isinstance(item, dict) and item.get("chat_info", {}).get("id")
        for item in payloads
    ), "Missing chat_info payload"


def run_full_smoke() -> None:
    token = register_and_login()
    check_authenticated_api(token)
    check_chat_stream(token)


def main() -> int:
    wait_for([f"{API_URL}/health", f"{INFERENCE_URL}/health", WEBUI_URL])
    check_health()
    check_models()
    check_webui()

    if SMOKE_PROFILE == "full":
        run_full_smoke()
    elif SMOKE_PROFILE != "verify":
        raise RuntimeError(f"Unsupported STACK_SMOKE_PROFILE: {SMOKE_PROFILE}")

    print(f"Smoke checks passed ({SMOKE_PROFILE}).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
