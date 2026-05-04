$ErrorActionPreference = "Stop"

$root = Split-Path -Parent $PSScriptRoot

function Sync-EnvDirectory {
    param(
        [string]$SourceDir,
        [string]$TargetDir
    )

    New-Item -ItemType Directory -Force -Path $TargetDir | Out-Null
    Get-ChildItem -Path $TargetDir -Filter *.env -File -ErrorAction SilentlyContinue | Remove-Item -Force
    Get-ChildItem -Path $SourceDir -Filter *.env -File | Copy-Item -Destination $TargetDir -Force
}

Sync-EnvDirectory -SourceDir (Join-Path $root "env\staging") -TargetDir (Join-Path $root "k8s\overlays\staging\generated")
Sync-EnvDirectory -SourceDir (Join-Path $root "env\prod") -TargetDir (Join-Path $root "k8s\overlays\prod\generated")

Write-Host "Synced Kubernetes env inputs into overlay-local generated directories."
