$ErrorActionPreference = "Stop"

$root = Split-Path -Parent $PSScriptRoot

git -C $root submodule update --init --recursive
if ($LASTEXITCODE -ne 0) {
    throw "git submodule update failed"
}

New-Item -ItemType Directory -Force -Path (Join-Path $root "artifacts\models") | Out-Null
New-Item -ItemType Directory -Force -Path (Join-Path $root "artifacts\tokenizers") | Out-Null
