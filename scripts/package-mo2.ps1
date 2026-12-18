[CmdletBinding()]
param(
    [string]$BuildRoot = (Join-Path $PSScriptRoot '../out/build'),
    [string]$OutputRoot = (Join-Path $PSScriptRoot '../out/packages'),
    [string]$Name = ('local-' + (Get-Date -Format 'yyyyMMdd-HHmmss'))
)

$ErrorActionPreference = 'Stop'
if ($Name -notmatch '^[A-Za-z0-9][A-Za-z0-9._-]*$') { throw 'Invalid package directory name.' }
if ($env:GITHUB_ACTIONS) { throw 'This wrapper is for local testing only.' }
$run = Join-Path $OutputRoot $Name
$scriptPath = Join-Path $PSScriptRoot 'release_bundle.py'
foreach ($variant in 'noavx', 'avx', 'avx2', 'avx512') {
    $preset = if ($variant -eq 'noavx') { 'vs2022-windows' } else { "vs2022-windows-$variant" }
    python -B $scriptPath collect --build (Join-Path $BuildRoot $preset) --variant $variant --output (Join-Path $run "inputs/build-$variant")
    if ($LASTEXITCODE -ne 0) { throw "Build verification failed for $variant" }
}
python -B $scriptPath assemble --inputs (Join-Path $run 'inputs') --output (Join-Path $run 'local')
if ($LASTEXITCODE -ne 0) { throw 'Local archive verification failed.' }
Get-ChildItem -LiteralPath (Join-Path $run 'local') -File | Select-Object FullName, Length
