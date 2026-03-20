<#
.SYNOPSIS
A helper script to reliably authenticate NotebookLM MCP.

.DESCRIPTION
This script resolves the two main issues with running notebooklm-mcp-auth on Windows:
1. It automatically finds the script in the Python Scripts directory (which is often missing from PATH).
2. It detects if Chrome is running and offers to safely close it, since the auth script requires port 9222 (which regular Chrome blocks).

.EXAMPLE
.\authenticate-notebooklm.ps1
#>

# 1. Locate the python scripts directory
$pythonScripts = "$env:APPDATA\python\Python312\Scripts\notebooklm-mcp-auth.exe"
if (-not (Test-Path $pythonScripts)) {
    Write-Host "notebooklm-mcp-auth.exe not found at $pythonScripts." -ForegroundColor Red
    Write-Host "Please ensure it is installed via pip (pip install notebooklm-mcp-server)."
    exit 1
}

# 2. Check if Chrome is running
$chromeProcs = Get-Process -Name chrome -ErrorAction SilentlyContinue
if ($chromeProcs) {
    Write-Host "WARNING: Google Chrome is currently running." -ForegroundColor Yellow
    Write-Host "The NotebookLM authentication process requires an exclusive Remote Debugging connection."
    Write-Host "It cannot connect if regular Chrome windows are already open."
    
    $response = Read-Host "Do you want to FORCE CLOSE Chrome now? All unsaved work in Chrome will be lost (Y/n)"
    if ($response -eq 'Y' -or $response -eq 'y' -or [string]::IsNullOrWhiteSpace($response)) {
        Stop-Process -Name chrome -Force
        Write-Host "Chrome closed." -ForegroundColor Green
    } else {
        Write-Host "Authentication canceled." -ForegroundColor Yellow
        Write-Host "Please close all Chrome windows manually and try again."
        exit 1
    }
}

# 3. Run the Auth executable
Write-Host "Launching NotebookLM authentication..." -ForegroundColor Cyan
& $pythonScripts
