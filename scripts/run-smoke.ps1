$ErrorActionPreference = "Stop"

$root = Split-Path -Parent $PSScriptRoot
$composeEnvFile = if ($env:COMPOSE_ENV_FILE) { $env:COMPOSE_ENV_FILE } else { Join-Path $root "env\dev\compose.env" }

docker compose --env-file $composeEnvFile -f (Join-Path $root "compose.yaml") run --rm smoke
if ($LASTEXITCODE -ne 0) {
    throw "Smoke test run failed"
}
