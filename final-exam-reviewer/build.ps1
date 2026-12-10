# Builds both Physics 82 Final Exam Reviewer documents in final-exam-reviewer/tex/
# and copies the compiled PDFs into final-exam-reviewer/.
#
# Usage (from repo root):
#   powershell -ExecutionPolicy Bypass -File ".\final-exam-reviewer\build.ps1"
#   powershell -ExecutionPolicy Bypass -File ".\final-exam-reviewer\build.ps1" -Verify
#   powershell -ExecutionPolicy Bypass -File ".\final-exam-reviewer\build.ps1" -Only reviewer-solutions
param(
    [string]$Only = "",
    [switch]$Verify
)

$ErrorActionPreference = "Stop"
$root = $PSScriptRoot
$texDir = Join-Path $root "tex"

if ($Verify) {
    Write-Host "==> verifying all numerical calculations with verify_all.py"
    python (Join-Path $root "verify_all.py")
    if ($LASTEXITCODE -ne 0) { throw "verify_all.py failed" }
}

$docs = [ordered]@{
    "reviewer-solutions"    = "01-Reviewer-Solutions.pdf"
    "pattern-practice-sets" = "02-Pattern-Practice-Sets.pdf"
}

foreach ($name in $docs.Keys) {
    if ($Only -and $Only -ne $name) { continue }
    $texFile = Join-Path $texDir "$name.tex"
    if (-not (Test-Path $texFile)) { throw "Missing TeX file: $texFile" }

    Write-Host "==> compiling $name"
    Push-Location $texDir
    try {
        latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=build "$name.tex"
        if ($LASTEXITCODE -ne 0) { throw "latexmk failed for $name (see $texDir\build\$name.log)" }
    } finally {
        Pop-Location
    }
    Copy-Item (Join-Path $texDir "build\$name.pdf") (Join-Path $root $docs[$name]) -Force
    Write-Host "    -> $($docs[$name])"
}
