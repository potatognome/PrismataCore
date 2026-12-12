param(
    [ValidateSet("strict", "advisory")]
    [string]$Mode = "strict",
    [string]$TargetPath
)

$driver = Join-Path $PSScriptRoot "Invoke-SharedPolicyScan.ps1"
& $driver -Repository "PrismataCorp" -Mode $Mode -TargetPath $TargetPath
exit $LASTEXITCODE

