$ErrorActionPreference = "Stop"

$root = Split-Path -Parent $PSScriptRoot
$inferenceEnvFile = if ($env:INFERENCE_ENV_FILE) { $env:INFERENCE_ENV_FILE } else { Join-Path $root "env\dev\inference.env" }

if (Test-Path $inferenceEnvFile) {
    Get-Content $inferenceEnvFile | ForEach-Object {
        if ($_ -match '^\s*#' -or $_ -notmatch '=') {
            return
        }
        $parts = $_ -split '=', 2
        $name = $parts[0].Trim()
        $value = $parts[1].Trim()
        Set-Item -Path "env:$name" -Value $value
    }
}

$modelId = if ($env:MODEL_ID) { $env:MODEL_ID } else { "fidel-chat-v1-125M" }
$tokenizerPath = if ($env:TOKENIZER_PATH) { $env:TOKENIZER_PATH } else { "tokenizers/amharic-bpe-tokenizer-25k.model" }
$tokenizerFile = Split-Path $tokenizerPath -Leaf

$modelCandidates = @(
    (Join-Path $root "fidel-gpt\models\$modelId"),
    (Join-Path $root "fidel-inference\app\models\$modelId")
)
$modelSource = $modelCandidates | Where-Object { Test-Path $_ } | Select-Object -First 1
if (-not $modelSource) {
    throw "Unable to locate model assets for $modelId"
}

$tokenizerCandidates = @(
    (Join-Path $root ("fidel-gpt\" + $tokenizerPath.Replace("/", "\"))),
    (Join-Path $root "fidel-gpt\tokenizers\$tokenizerFile"),
    (Join-Path $root ("fidel-inference\app\" + $tokenizerPath.Replace("/", "\")))
)
$tokenizerSource = $tokenizerCandidates | Where-Object { Test-Path $_ } | Select-Object -First 1
if (-not $tokenizerSource) {
    throw "Unable to locate tokenizer asset for $tokenizerPath"
}

$modelTarget = Join-Path $root "artifacts\models\$modelId"
$tokenizerTarget = Join-Path $root "artifacts\tokenizers"
$modelListSource = Join-Path $root "fidel-inference\app\models\list.json"
$vocabSource = [System.IO.Path]::ChangeExtension($tokenizerSource, ".vocab")

if (Test-Path $modelTarget) {
    Remove-Item -Recurse -Force $modelTarget
}
New-Item -ItemType Directory -Force -Path $modelTarget | Out-Null
New-Item -ItemType Directory -Force -Path $tokenizerTarget | Out-Null
Copy-Item (Join-Path $modelSource "*") $modelTarget -Recurse -Force

if (Test-Path $modelListSource) {
    Copy-Item $modelListSource (Join-Path $root "artifacts\models\list.json") -Force
}

Copy-Item $tokenizerSource (Join-Path $tokenizerTarget $tokenizerFile) -Force
if (Test-Path $vocabSource) {
    Copy-Item $vocabSource (Join-Path $tokenizerTarget (Split-Path $vocabSource -Leaf)) -Force
}

Write-Host "Synced model assets for $modelId"
