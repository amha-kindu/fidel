from __future__ import annotations

import json


def register_and_login(client, email: str, password: str) -> str:
    register_response = client.post(
        "/api/v1/auth/register",
        json={"email": email, "password": password},
    )
    register_response.raise_for_status()

    login_response = client.post(
        "/api/v1/auth/login",
        json={"email": email, "password": password},
    )
    login_response.raise_for_status()

    return login_response.json()["access_token"]


def test_api_health(api_client):
    response = api_client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_inference_contract(inference_client):
    health_response = inference_client.get("/health")
    assert health_response.status_code == 200
    assert health_response.json() == {"status": "ok"}

    models_response = inference_client.get("/v1/models")
    assert models_response.status_code == 200
    payload = models_response.json()
    assert payload["object"] == "list"
    assert payload["data"]


def test_webui_homepage(webui_client):
    response = webui_client.get("/")
    assert response.status_code == 200
    assert "html" in response.text.lower()


def test_authenticated_chat_stream(api_client, user_credentials):
    token = register_and_login(
        api_client,
        user_credentials["email"],
        user_credentials["password"],
    )

    me_response = api_client.get(
        "/api/v1/users/me",
        headers={"Authorization": f"Bearer {token}"},
    )
    assert me_response.status_code == 200
    assert me_response.json()["email"] == user_credentials["email"]

    lines: list[str] = []
    with api_client.stream(
        "POST",
        "/api/v1/chats/stream",
        json={"message": "Selam", "max_history": 5},
        headers={"Authorization": f"Bearer {token}"},
    ) as response:
        assert response.status_code == 200
        assert response.headers["x-conversation-id"]
        for line in response.iter_lines():
            if line:
                lines.append(line)

    data_lines = [line for line in lines if line.startswith("data: ")]
    assert data_lines

    parsed = []
    for line in data_lines:
        raw = line.removeprefix("data: ")
        if raw == "[DONE]":
            parsed.append(raw)
            continue
        parsed.append(json.loads(raw))

    assert parsed[-1] == "[DONE]"
    assert any(
        isinstance(item, dict) and item.get("chat_info", {}).get("id")
        for item in parsed
    )
