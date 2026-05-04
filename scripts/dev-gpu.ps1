$ErrorActionPreference = "Stop"

$root = Split-Path -Parent $PSScriptRoot
$composeEnvFile = if ($env:COMPOSE_ENV_FILE) { $env:COMPOSE_ENV_FILE } else { Join-Path $root "env\dev\compose.env" }

& (Join-Path $PSScriptRoot "bootstrap.ps1")
& (Join-Path $PSScriptRoot "sync-model-assets.ps1")
docker compose --env-file $composeEnvFile -f (Join-Path $root "compose.yaml") -f (Join-Path $root "compose.gpu.yaml") build
if ($LASTEXITCODE -ne 0) {
    throw "docker compose build failed"
}
docker compose --env-file $composeEnvFile -f (Join-Path $root "compose.yaml") -f (Join-Path $root "compose.gpu.yaml") up -d
if ($LASTEXITCODE -ne 0) {
    throw "docker compose up failed"
}
& (Join-Path $PSScriptRoot "wait-for-stack.ps1")
docker compose --env-file $composeEnvFile -f (Join-Path $root "compose.yaml") -f (Join-Path $root "compose.gpu.yaml") run --rm smoke
if ($LASTEXITCODE -ne 0) {
    throw "Smoke test run failed"
}
