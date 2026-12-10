# Builds the Physics 82.1 Moving Exam Reviewer from moving-exam/tex/
# and copies the PDF into moving-exam/.
#
# Usage (from repo root):
#   powershell -ExecutionPolicy Bypass -File ".\moving-exam\build.ps1"
#   powershell -ExecutionPolicy Bypass -File ".\moving-exam\build.ps1" -Verify
param(
    [switch]$Verify
)

$ErrorActionPreference = "Stop"
$root = $PSScriptRoot
$texDir = Join-Path $root "tex"

if ($Verify) {
    Write-Host "==> verifying all numerical answers with verify_all.py"
    python (Join-Path $root "verify_all.py")
    if ($LASTEXITCODE -ne 0) { throw "verify_all.py failed" }
}

Write-Host "==> compiling moving-exam"
Push-Location $texDir
try {
    latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=build "moving-exam.tex"
    if ($LASTEXITCODE -ne 0) { throw "latexmk failed (see $texDir\build\moving-exam.log)" }
} finally {
    Pop-Location
}
Copy-Item (Join-Path $texDir "build\moving-exam.pdf") (Join-Path $root "82.1-Moving-Exam-Reviewer.pdf") -Force
Write-Host "    -> 82.1-Moving-Exam-Reviewer.pdf"
