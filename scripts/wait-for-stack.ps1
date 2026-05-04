$ErrorActionPreference = "Stop"

$root = Split-Path -Parent $PSScriptRoot
$composeEnvFile = if ($env:COMPOSE_ENV_FILE) { $env:COMPOSE_ENV_FILE } else { Join-Path $root "env\dev\compose.env" }

if (Test-Path $composeEnvFile) {
    Get-Content $composeEnvFile | ForEach-Object {
        if ($_ -match '^\s*#' -or $_ -notmatch '=') {
            return
        }
        $parts = $_ -split '=', 2
        Set-Item -Path ("env:" + $parts[0].Trim()) -Value $parts[1].Trim()
    }
}

$apiPort = if ($env:API_PORT) { $env:API_PORT } else { "8000" }
$inferencePort = if ($env:INFERENCE_PORT) { $env:INFERENCE_PORT } else { "7890" }
$webuiPort = if ($env:WEBUI_PORT) { $env:WEBUI_PORT } else { "3000" }

$targets = @(
    "http://127.0.0.1:$apiPort/health",
    "http://127.0.0.1:$inferencePort/health",
    "http://127.0.0.1:$webuiPort/"
)

$deadline = (Get-Date).AddMinutes(5)
while ((Get-Date) -lt $deadline) {
    $pending = @()
    foreach ($target in $targets) {
        try {
            $response = Invoke-WebRequest -Uri $target -TimeoutSec 5 -UseBasicParsing
            if ($response.StatusCode -ge 400) {
                $pending += $target
            }
        } catch {
            $pending += $target
        }
    }

    if ($pending.Count -eq 0) {
        Write-Host "All services are healthy."
        exit 0
    }

    Start-Sleep -Seconds 5
}

throw "Timed out waiting for stack services"
