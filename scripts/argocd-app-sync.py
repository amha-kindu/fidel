from __future__ import annotations

import argparse
import json
import os
import ssl
import time
import urllib.error
import urllib.parse
import urllib.request


def env(name: str, default: str | None = None) -> str | None:
    value = os.getenv(name)
    if value:
        return value
    return default


def build_base_url(server: str) -> str:
    server = server.rstrip("/")
    if server.startswith("http://") or server.startswith("https://"):
        return server
    return f"https://{server}"


def build_context(insecure: bool) -> ssl.SSLContext | None:
    if not insecure:
        return None
    return ssl._create_unverified_context()


def request_json(
    *,
    method: str,
    url: str,
    token: str,
    payload: dict | None = None,
    insecure: bool,
) -> dict:
    body = None
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json",
    }
    if payload is not None:
        body = json.dumps(payload).encode("utf-8")

    request = urllib.request.Request(url, method=method, data=body, headers=headers)
    try:
        with urllib.request.urlopen(request, timeout=30, context=build_context(insecure)) as response:
            text = response.read().decode("utf-8")
            return json.loads(text) if text else {}
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"Argo CD API request failed: {exc.code} {detail}") from exc


def sync_application(server: str, token: str, app: str, revision: str | None, insecure: bool) -> None:
    encoded_app = urllib.parse.quote(app, safe="")
    payload: dict[str, str] = {}
    if revision:
        payload["revision"] = revision
    request_json(
        method="POST",
        url=f"{build_base_url(server)}/api/v1/applications/{encoded_app}/sync",
        token=token,
        payload=payload,
        insecure=insecure,
    )


def fetch_application(server: str, token: str, app: str, insecure: bool) -> dict:
    encoded_app = urllib.parse.quote(app, safe="")
    return request_json(
        method="GET",
        url=f"{build_base_url(server)}/api/v1/applications/{encoded_app}",
        token=token,
        insecure=insecure,
    )


def wait_for_application(
    server: str,
    token: str,
    app: str,
    timeout_seconds: int,
    insecure: bool,
) -> None:
    deadline = time.time() + timeout_seconds

    while time.time() < deadline:
        payload = fetch_application(server, token, app, insecure)
        status = payload.get("status") or {}
        sync_status = (status.get("sync") or {}).get("status")
        health_status = (status.get("health") or {}).get("status")
        operation_phase = ((status.get("operationState") or {}).get("phase"))

        if operation_phase == "Failed":
            message = ((status.get("operationState") or {}).get("message")) or "unknown error"
            raise RuntimeError(f"Argo CD sync failed for {app}: {message}")

        if sync_status == "Synced" and health_status == "Healthy":
            print(f"{app} is Synced and Healthy.")
            return

        print(
            f"Waiting for {app}: sync={sync_status or 'Unknown'} "
            f"health={health_status or 'Unknown'} operation={operation_phase or 'Idle'}"
        )
        time.sleep(10)

    raise TimeoutError(f"Timed out waiting for {app} to become Synced and Healthy.")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Trigger and wait for Argo CD application syncs.")
    parser.add_argument(
        "--server",
        default=env("ARGOCD_SERVER"),
        help="Argo CD server URL or host. Defaults to ARGOCD_SERVER.",
    )
    parser.add_argument(
        "--token",
        default=env("ARGOCD_AUTH_TOKEN"),
        help="Argo CD bearer token. Defaults to ARGOCD_AUTH_TOKEN.",
    )
    parser.add_argument("--app", required=True, help="Application name.")
    parser.add_argument(
        "--revision",
        default=None,
        help="Optional revision to sync to. Defaults to the application's target revision.",
    )
    parser.add_argument(
        "--timeout",
        type=int,
        default=900,
        help="Wait timeout in seconds for the wait action.",
    )
    parser.add_argument(
        "--insecure",
        action="store_true",
        default=env("ARGOCD_INSECURE", "false").lower() == "true",
        help="Disable TLS certificate verification.",
    )

    subparsers = parser.add_subparsers(dest="command", required=True)
    subparsers.add_parser("sync", help="Trigger a sync and exit.")
    subparsers.add_parser("wait", help="Wait for the app to become Synced and Healthy.")
    subparsers.add_parser("sync-and-wait", help="Trigger a sync, then wait for health.")
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    if not args.server:
        raise SystemExit("Missing Argo CD server. Set --server or ARGOCD_SERVER.")
    if not args.token:
        raise SystemExit("Missing Argo CD token. Set --token or ARGOCD_AUTH_TOKEN.")

    if args.command in {"sync", "sync-and-wait"}:
        sync_application(args.server, args.token, args.app, args.revision, args.insecure)
    if args.command in {"wait", "sync-and-wait"}:
        wait_for_application(args.server, args.token, args.app, args.timeout, args.insecure)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
