$ErrorActionPreference = "Stop"

$repoRoot = Split-Path -Parent $PSScriptRoot
Set-Location (Join-Path $repoRoot "frontend")

if (-not (Test-Path ".next\BUILD_ID")) {
    npm run build
}

npm run start -- -H 127.0.0.1 -p 3000
