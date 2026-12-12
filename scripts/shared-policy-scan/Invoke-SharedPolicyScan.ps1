param(
    [Parameter(Mandatory = $true)]
    [ValidateSet("Alexandria", "Seshat", "PrismataCore", "PrismataSDK", "PrismataCorp", "Sia")]
    [string]$Repository,

    [Parameter(Mandatory = $false)]
    [ValidateSet("strict", "advisory")]
    [string]$Mode = "strict",

    [Parameter(Mandatory = $false)]
    [string]$TargetPath
)

$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$coreRoot = (Resolve-Path (Join-Path $scriptDir "..\..")).Path
$workspaceRoot = (Resolve-Path (Join-Path $coreRoot "..")).Path
$policyRoot = Join-Path $coreRoot "validators\shared\policies"
$scannerPath = Join-Path $coreRoot "validators\scan_udi_fields.py"

$repoMap = @{
    "Alexandria"  = Join-Path $workspaceRoot "Alexandria"
    "Seshat"      = Join-Path $workspaceRoot "Seshat"
    "PrismataCore"= Join-Path $workspaceRoot "PrismataCore"
    "PrismataSDK" = Join-Path $workspaceRoot "PrismataSDK"
    "PrismataCorp"= Join-Path $workspaceRoot "PrismataCorp"
    "Sia"         = Join-Path $workspaceRoot "Sia"
}

$target = $TargetPath
if ([string]::IsNullOrWhiteSpace($target)) {
    $target = $repoMap[$Repository]
}

if (-not (Test-Path $target)) {
    throw "Target path not found: $target"
}

if (-not (Test-Path $scannerPath)) {
    throw "Scanner not found: $scannerPath"
}

if (-not (Test-Path $policyRoot)) {
    throw "Policy root not found: $policyRoot"
}

Write-Host "Running shared policy scan: repo=$Repository mode=$Mode target=$target"

python $scannerPath $target -o --policy-root $policyRoot --repository $Repository --mode $Mode --output terminal --table-mode full
exit $LASTEXITCODE

