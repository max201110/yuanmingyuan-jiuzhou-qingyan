Set-Location -LiteralPath $PSScriptRoot
$env:TEMP = Join-Path $PSScriptRoot 'temp'
$env:TMP = $env:TEMP
[void][System.IO.Directory]::CreateDirectory($env:TEMP)
