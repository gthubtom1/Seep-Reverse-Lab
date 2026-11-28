#Requires -Version 5.1
# Compatibility entry for case-init.ps1. Domain matching is shared with Pi and DSH.
param(
    [string] $Hint = '',
    [string] $OutDir = '',
    [string] $ProjectRoot = ''
)
$ErrorActionPreference = 'Stop'
try {
    $node = Get-Command node -ErrorAction Stop
    . (Join-Path $PSScriptRoot 'lib/WorkRoot.ps1')
    $resolvedProject = Resolve-ReverseProjectRoot -RequestedRoot $ProjectRoot
    if ([string]::IsNullOrWhiteSpace($OutDir)) {
        $OutDir = Join-Path (Join-Path $resolvedProject 'work') ('master-route-' + (Get-Date -Format 'yyyyMMdd-HHmmss'))
    }
    $router = Join-Path $PSScriptRoot 'domain-route.cjs'
    # A temporary UTF-8 input file avoids native-command quoting losses for paths,
    # quotes and multiline task text in Windows PowerShell 5.1.
    $hintFile = Join-Path ([IO.Path]::GetTempPath()) ('seep-route-' + [guid]::NewGuid().ToString('n') + '.txt')
    try {
        [IO.File]::WriteAllText($hintFile, $Hint, (New-Object System.Text.UTF8Encoding $false))
        & $node.Source $router --hint-file $hintFile --out-dir $OutDir --project-root $resolvedProject
        if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
    } finally {
        if ($hintFile -and (Test-Path -LiteralPath $hintFile)) { Remove-Item -LiteralPath $hintFile -Force }
    }
} catch {
    Write-Error $_.Exception.Message
    exit 2
}
