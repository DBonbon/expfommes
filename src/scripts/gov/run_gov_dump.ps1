# run_gov_dump.ps1
#
# Runs dump_gov_pages.py on Render and copies the output back to local in
# one shot — no manual ssh-then-cd-then-run-then-scp sequence needed.
#
# Works because `ssh render "cmd1 && cmd2"` runs a single non-interactive
# remote shell where `cd` persists for the rest of that one command string
# — unlike separate interactive `ssh render` calls, where each connection
# starts a fresh shell and an earlier `cd` doesn't carry over.
#
# Usage:
#   .\run_gov_dump.ps1                # ids mode (default)
#   .\run_gov_dump.ps1 -Mode content   # full content dump

param(
    [ValidateSet("ids", "content")]
    [string]$Mode = "ids"
)

$ErrorActionPreference = "Stop"

$timestamp   = Get-Date -Format "yyyy-MM-dd_HHmmss"
$remoteOut   = "/tmp/gov-dump-$timestamp.txt"
$localDir    = "C:\Users\yrfri\pycharmProjects\fommes\src\scripts\gov"
$localOut    = Join-Path $localDir "gov-dump-$timestamp.txt"

Write-Host "Running dump on Render (mode=$Mode)..."

# NOTE: home dir on connect is ~/project/src ; manage.py lives one `cd src`
# deeper, at ~/project/src/src — confirmed from the working session. If
# Render's directory layout ever changes, this is the line to fix.
$remoteCmd = "cd src && GOV_DUMP_MODE=$Mode python manage.py shell < scripts/gov/dump_gov_pages.py > $remoteOut 2>&1"

ssh render $remoteCmd
if ($LASTEXITCODE -ne 0) {
    Write-Warning "ssh command exited non-zero ($LASTEXITCODE) — check output below before trusting it."
}

Write-Host "Copying output back to local..."
scp "render:${remoteOut}" $localOut

Write-Host ""
Write-Host "Saved to: $localOut"
Write-Host "--- preview (first 30 lines) ---"
Get-Content $localOut -TotalCount 30