# Academic Outreach System - PowerShell Runner
# Convenient interface for Windows users
param(
    [string]$Command = "status",
    [string]$Language = "",
    [int]$MaxResults = 20,
    [int]$MaxEmails = 0,
    [string]$Format = "csv",
    [int]$Days = 365,
    [switch]$Verbose
)

# Color functions
function Write-ColorText {
    param([string]$Text, [string]$Color = "White")
    Write-Host $Text -ForegroundColor $Color
}

function Write-Header {
    param([string]$Text)
    Write-ColorText "`n$Text" "Cyan"
    Write-ColorText ("=" * $Text.Length) "Cyan"
}

function Write-Success {
    param([string]$Text)
    Write-ColorText "✅ $Text" "Green"
}

function Write-Warning {
    param([string]$Text)
    Write-ColorText "⚠️  $Text" "Yellow"
}

function Write-Error {
    param([string]$Text)
    Write-ColorText "❌ $Text" "Red"
}

function Write-Info {
    param([string]$Text)
    Write-ColorText "ℹ️  $Text" "Blue"
}

# Main script
Write-Header "Academic Outreach System - Fommes.org"

# Check if we're in the right directory
if (-not (Test-Path "config") -or -not (Test-Path "database")) {
    Write-Error "Please run this script from the academic_outreach directory"
    Write-Info "Current directory: $(Get-Location)"
    exit 1
}

# Activate virtual environment if it exists
$venvPaths = @(
    "academic_outreach_env\Scripts\Activate.ps1",
    "..\academic_outreach_env\Scripts\Activate.ps1",
    "venv\Scripts\Activate.ps1"
)

$venvActivated = $false
foreach ($venvPath in $venvPaths) {
    if (Test-Path $venvPath) {
        Write-Info "Activating virtual environment: $venvPath"
        try {
            & $venvPath
            $venvActivated = $true
            break
        } catch {
            Write-Warning "Failed to activate virtual environment: $venvPath"
        }
    }
}

if (-not $venvActivated) {
    Write-Warning "No virtual environment found or activated"
    Write-Info "Continuing with system Python..."
}

# Check if Python is available
try {
    $pythonVersion = python --version 2>&1
    Write-Info "Using Python: $pythonVersion"
} catch {
    Write-Error "Python not found in PATH"
    Write-Info "Please install Python or activate your virtual environment"
    exit 1
}

# Build command arguments
$arguments = @("runner.py", $Command.ToLower())

if ($Language) {
    $arguments += @("--language", $Language.ToLower())
}

if ($MaxResults -ne 20) {
    $arguments += @("--max-results", $MaxResults.ToString())
}

if ($MaxEmails -gt 0) {
    $arguments += @("--max-emails", $MaxEmails.ToString())
}

if ($Format -ne "csv") {
    $arguments += @("--format", $Format.ToLower())
}

if ($Days -ne 365) {
    $arguments += @("--days", $Days.ToString())
}

if ($Verbose) {
    $arguments += @("--verbose")
}

# Display command info
Write-Info "Command: $($Command.ToUpper())"
if ($Language) { Write-Info "Language: $($Language.ToUpper())" }
if ($Command -eq "discovery" -and $MaxResults -ne 20) { Write-Info "Max Results: $MaxResults" }
if ($Command -eq "outreach" -and $MaxEmails -gt 0) { Write-Info "Max Emails: $MaxEmails" }

Write-ColorText "`nExecuting..." "Gray"

# Execute the command
try {
    $startTime = Get-Date
    
    # Run the Python command
    & python @arguments
    $exitCode = $LASTEXITCODE
    
    $endTime = Get-Date
    $duration = ($endTime - $startTime).TotalSeconds
    
    Write-ColorText "`n" "White"
    Write-Info "Execution completed in $([math]::Round($duration, 1)) seconds"
    
    if ($exitCode -eq 0) {
        Write-Success "Command completed successfully"
    } else {
        Write-Error "Command failed with exit code: $exitCode"
    }
    
} catch {
    Write-Error "Failed to execute command: $($_.Exception.Message)"
    
    if ($Verbose) {
        Write-ColorText "`nFull error details:" "Red"
        Write-ColorText $_.Exception.ToString() "Red"
    }
    
    exit 1
}

# Show helpful information based on command
switch ($Command.ToLower()) {
    "status" {
        Write-Info "💡 Tip: Use 'discovery' to find new researchers"
    }
    "discovery" {
        Write-Info "💡 Tip: Use 'outreach' to send emails to discovered researchers"
    }
    "outreach" {
        Write-Info "💡 Tip: Use 'report' to see detailed statistics"
    }
    "full" {
        Write-Info "💡 Tip: Check logs/ directory for detailed results"
    }
    "test" {
        Write-Info "💡 Tip: Run tests regularly to ensure system health"
    }
    "report" {
        Write-Info "💡 Tip: Reports are saved in logs/ directory"
    }
    "export" {
        Write-Info "💡 Tip: Exported files are saved in exports/ directory"
    }
}

Write-ColorText "`nUsage examples:" "Yellow"
Write-ColorText "  .\run.ps1 status                    # Check system status" "Gray"
Write-ColorText "  .\run.ps1 discovery -Language english  # Find English researchers" "Gray"
Write-ColorText "  .\run.ps1 outreach -Language french    # Email French researchers" "Gray"
Write-ColorText "  .\run.ps1 full                      # Run complete campaign" "Gray"
Write-ColorText "  .\run.ps1 test                      # Run system tests" "Gray"
Write-ColorText "  .\run.ps1 report                    # Generate status report" "Gray"
Write-ColorText "  .\run.ps1 export -Language spanish -Format json  # Export data" "Gray"

exit $exitCode
