$ErrorActionPreference = "Stop"

if (-not (Test-Path -LiteralPath ".venv")) {
    python -m venv .venv
}

$python = ".\.venv\Scripts\python.exe"
& $python -m pip install --upgrade pip
& $python -m pip install -r requirements-local.txt

Write-Host "Local environment ready."
Write-Host "Activate with: .\.venv\Scripts\Activate.ps1"
Write-Host "Run notebook with: jupyter notebook"
