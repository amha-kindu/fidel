$ErrorActionPreference = "Stop"

$root = Split-Path -Parent $PSScriptRoot

git -C $root submodule update --init --recursive
if ($LASTEXITCODE -ne 0) {
    throw "git submodule update failed"
}
