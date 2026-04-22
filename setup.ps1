# 🜂 CNGSM - Environment Setup Script
# Architect: Cloves Nascimento

Write-Host "Initializing CNGSM Gênesis Environment..." -ForegroundColor Cyan

# 1. Create Directory Structure
$vaultDir = Join-Path $PSScriptRoot "genesis/vault"
if (!(Test-Path $vaultDir)) {
    New-Item -ItemType Directory -Path $vaultDir -Force
    Write-Host "[OK] Vault directory created: $vaultDir" -ForegroundColor Green
}

# 2. Check Dependencies
Write-Host "Checking dependencies..." -ForegroundColor Yellow

$rust = Get-Command rustc -ErrorAction SilentlyContinue
if ($rust) {
    Write-Host "[OK] Rust detected: $($rust.Version)" -ForegroundColor Green
} else {
    Write-Host "[!] Warning: Rust not detected. Validation binaries require rustc." -ForegroundColor Red
}

$python = Get-Command python -ErrorAction SilentlyContinue
if ($python) {
    Write-Host "[OK] Python detected." -ForegroundColor Green
} else {
    Write-Host "[!] Warning: Python not detected. Many orchestrators require Python." -ForegroundColor Red
}

Write-Host "`nCNGSM Genesis Protocol initialized." -ForegroundColor Cyan
Write-Host "Assinatura: 0x7F4A2B — Cloves Nascimento" -ForegroundColor Green
