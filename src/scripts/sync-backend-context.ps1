# scripts/sync-backend-context.ps1
#
# Regenerates the backend manifest and a full backend source dump for Claude.
# Self-locating: finds the repo root from its own location, so it works no
# matter where you run it from or where your terminal happens to be.
#
# Right-click this file -> "Run with PowerShell" whenever the backend changes.
# Or, from any location: & "C:\full\path\to\scripts\sync-backend-context.ps1"

$repoRoot = Split-Path $PSScriptRoot -Parent
Set-Location $repoRoot

Write-Host "Repo root: $repoRoot"
Write-Host ""

docker-compose exec python python manage.py export_manifest

$targets = Get-ChildItem -Path "src" -Recurse -Filter *.py -File | Where-Object {
    $_.FullName -notmatch '__pycache__' -and
    $_.FullName -notmatch 'migrations' -and
    $_.FullName -notmatch 'htmlcov' -and
    $_.Name -notmatch '\.bak' -and
    $_.FullName -notmatch '\\tests\\' -and
    $_.Name -ne '__init__.py'
}

$outFile = Join-Path $repoRoot "src\meta\upload\backend-source-export.txt"
if (Test-Path $outFile) { Remove-Item $outFile }

foreach ($f in $targets | Sort-Object FullName) {
    $rel = $f.FullName.Substring($repoRoot.Length + 1)
    Add-Content -Path $outFile -Value "# ===== $rel ====="
    Get-Content $f.FullName -Raw | Add-Content -Path $outFile
    Add-Content -Path $outFile -Value ""
}

Write-Host ""
Write-Host "Manifest:    src\meta\upload\backend-manifest.json"
Write-Host "Source dump: $outFile ($($targets.Count) files)"
Write-Host ""
Write-Host "Done. Upload both files to Claude."
Write-Host ""
Read-Host "Press Enter to close"