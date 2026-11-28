#Requires -Version 5.1
# Compatibility entry; the implementation travels with the local-tools skill.
$ErrorActionPreference = 'Stop'
& (Join-Path $PSScriptRoot '../skill/local-tools/scripts/tool-index.ps1') @args
exit $LASTEXITCODE
