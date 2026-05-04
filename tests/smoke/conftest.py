from __future__ import annotations

import os
import time
import uuid
from collections.abc import Generator

import httpx
import pytest


def _env(name: str, default: str) -> str:
    return os.getenv(name, default).rstrip("/")


@pytest.fixture(scope="session")
def api_url() -> str:
    return _env("STACK_API_URL", "http://127.0.0.1:8000")


@pytest.fixture(scope="session")
def inference_url() -> str:
    return _env("STACK_INFERENCE_URL", "http://127.0.0.1:7890")


@pytest.fixture(scope="session")
def webui_url() -> str:
    return _env("STACK_WEBUI_URL", "http://127.0.0.1:3000")


@pytest.fixture(scope="session")
def api_client(api_url: str) -> Generator[httpx.Client, None, None]:
    with httpx.Client(base_url=api_url, timeout=30.0) as client:
        yield client


@pytest.fixture(scope="session")
def inference_client(inference_url: str) -> Generator[httpx.Client, None, None]:
    with httpx.Client(base_url=inference_url, timeout=30.0) as client:
        yield client


@pytest.fixture(scope="session")
def webui_client(webui_url: str) -> Generator[httpx.Client, None, None]:
    with httpx.Client(base_url=webui_url, timeout=30.0, follow_redirects=True) as client:
        yield client


@pytest.fixture(scope="session", autouse=True)
def wait_for_services(api_url: str, inference_url: str, webui_url: str) -> None:
    targets = [
        f"{api_url}/health",
        f"{inference_url}/health",
        webui_url,
    ]
    deadline = time.time() + 180
    with httpx.Client(timeout=5.0, follow_redirects=True) as client:
        while time.time() < deadline:
            ready = True
            for target in targets:
                try:
                    response = client.get(target)
                    if response.status_code >= 400:
                        ready = False
                        break
                except httpx.HTTPError:
                    ready = False
                    break
            if ready:
                return
            time.sleep(3)
    raise RuntimeError("Timed out waiting for stack services")


@pytest.fixture()
def user_credentials() -> dict[str, str]:
    email = f"smoke-{uuid.uuid4()}@example.com"
    return {
        "email": email,
        "password": "secret123",
    }


def register_and_login(client: httpx.Client, email: str, password: str) -> str:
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

