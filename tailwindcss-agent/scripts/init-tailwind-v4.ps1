<#
.SYNOPSIS
Initializes a new Tailwind CSS v4 static build environment in the current directory.

.DESCRIPTION
This script installs the necessary Tailwind CSS v4 CLI dependencies and generates an input.css
with the `@import "tailwindcss";` directive if it doesn't already exist. It is intended to be run
by the tailwindcss-agent to quickly scaffold production-ready vanilla HTML environments.
#>

[CmdletBinding()]
param (
    [string]$InputCssPath = ".\src\input.css",
    [string]$OutputDir = ".\dist"
)

Write-Host "Initializing Tailwind CSS v4 environment..." -ForegroundColor Cyan

# Check if npm is available
if (-not (Get-Command npm -ErrorAction SilentlyContinue)) {
    Write-Error "npm is not installed or not in PATH."
    exit 1
}

# Initialize package.json if it doesn't exist
if (-not (Test-Path "package.json")) {
    Write-Host "Creating package.json..."
    npm init -y | Out-Null
}

# Install Tailwind CSS v4 and the CLI tool
Write-Host "Installing tailwindcss and @tailwindcss/cli..."
npm install tailwindcss @tailwindcss/cli

# Create source directory structure
$srcDir = Split-Path $InputCssPath
if (-not (Test-Path $srcDir)) {
    New-Item -ItemType Directory -Force -Path $srcDir | Out-Null
}

# Create base CSS file
if (-not (Test-Path $InputCssPath)) {
    Write-Host "Creating $InputCssPath with base configuration..."
    $cssContent = @"
@import "tailwindcss";

@theme {
  /* Add your custom design tokens here */
}
"@
    Set-Content -Path $InputCssPath -Value $cssContent
}

# Update package.json scripts for building and watching
$packageJsonPath = "package.json"
if (Test-Path $packageJsonPath) {
    Write-Host "Adding build scripts to package.json..."
    $json = Get-Content $packageJsonPath | ConvertFrom-Json
    
    if (-not $json.scripts) {
        $json | Add-Member -Name "scripts" -MemberType NoteProperty -Value @{}
    }
    
    $json.scripts | Add-Member -Name "dev" -MemberType NoteProperty -Value "npx @tailwindcss/cli -i $InputCssPath -o $OutputDir/output.css --watch" -Force
    $json.scripts | Add-Member -Name "build" -MemberType NoteProperty -Value "npx @tailwindcss/cli -i $InputCssPath -o $OutputDir/output.css --minify" -Force
    
    $json | ConvertTo-Json -Depth 20 | Set-Content $packageJsonPath
}

Write-Host "Tailwind CSS v4 initialization complete!" -ForegroundColor Green
Write-Host "Run 'npm run dev' to start the watcher." -ForegroundColor Yellow
