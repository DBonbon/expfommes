# src/scripts/sync-backend-context.ps1  (PowerShell)  -- frontend-sync pipeline, D-075
#
# Same as sync-backend-context.sh (the WSL version, preferred):
#   1. regenerates src\meta\upload\backend-manifest.json (only rewritten when it changed)
#   2. runs the frontend parity check against it (frontend\, if present)
#
# Usage, from anywhere:
#   & "...\src\scripts\sync-backend-context.ps1"                 # sync + parity
#   & "...\src\scripts\sync-backend-context.ps1" -NoParity       # sync only
#   & "...\src\scripts\sync-backend-context.ps1" -SourceDump     # also write backend-source-export.txt
#   add -Pause when started by right-click "Run with PowerShell", to keep the window open
#
# Exit code: 0 = in sync, 1 = parity problems, other = sync failed.
param([switch]$NoParity, [switch]$SourceDump, [switch]$Pause)

$projectRoot = Split-Path (Split-Path $PSScriptRoot -Parent) -Parent
$src = Join-Path $projectRoot "src"
$manifest = Join-Path $src "meta\upload\backend-manifest.json"
Set-Location $projectRoot
$code = 0

Write-Host "== Backend manifest"
$running = docker-compose ps -q python
if ($running) {
    docker-compose exec -T python python manage.py export_manifest
} else {
    docker-compose run --rm --no-deps --entrypoint "" python python manage.py export_manifest
}
if ($LASTEXITCODE -ne 0) { $code = $LASTEXITCODE }

if ($code -eq 0 -and $SourceDump) {
    $outFile = Join-Path $src "meta\upload\backend-source-export.txt"
    $targets = Get-ChildItem -Path $src -Recurse -Filter *.py -File | Where-Object {
        $_.FullName -notmatch '__pycache__|migrations|htmlcov|\tests\' -and
        $_.Name -notmatch '\.bak' -and $_.Name -ne '__init__.py'
    } | Sort-Object FullName
    $sb = New-Object System.Text.StringBuilder
    foreach ($f in $targets) {
        [void]$sb.AppendLine("# ===== $($f.FullName.Substring($src.Length + 1)) =====")
        [void]$sb.AppendLine((Get-Content $f.FullName -Raw))
    }
    [IO.File]::WriteAllText($outFile, $sb.ToString())
    Write-Host "Source dump: $outFile ($($targets.Count) files)"
}

if ($code -eq 0 -and -not $NoParity) {
    $diff = Join-Path $projectRoot "frontend\scripts\diff-backend-frontend.js"
    if (Test-Path $diff) {
        Write-Host ""
        Write-Host "== Frontend parity"
        node $diff $manifest
        $code = $LASTEXITCODE
    } else {
        Write-Host "frontend\ not found: run 'npm run parity' in the frontend repo."
    }
}

if ($Pause) { Read-Host "Press Enter to close" }
exit $code
