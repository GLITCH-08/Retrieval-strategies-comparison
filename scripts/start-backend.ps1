$ErrorActionPreference = "Stop"

$repoRoot = Split-Path -Parent $PSScriptRoot
Set-Location (Join-Path $repoRoot "backend")

python -m uvicorn app.main:app --host 127.0.0.1 --port 8000

