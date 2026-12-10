<#
.SYNOPSIS
Creates a safe Prismata repository folder scaffold.

.DESCRIPTION
Creates the required Prismata repository folders and files without overwriting
existing files or folders. Optional folders can be added, and explicitly listed
files can be removed from the target directory.

.PARAMETER RequiredFolders
The required top-level folders to create. The canonical and evolution subfolders
defined by the repository structure are always included.

.PARAMETER OptionalFolders
Additional folders to create. The default list contains the optional test folders.

.PARAMETER TargetDirectory
The repository directory to scaffold. Defaults to the directory containing this script.

.PARAMETER FilesToRemove
Relative file paths to remove explicitly. Directories and existing files outside
the target directory are never removed.

.EXAMPLE
.\Scaffold_Prismata_App.ps1
Scaffolds the Prismata minimum structure in the script's root directory.

.EXAMPLE
.\Scaffold_Prismata_App.ps1 -TargetDirectory C:\Repositories\MyPrismataApp
Scaffolds the minimum structure in a separate repository directory.

.EXAMPLE
.\Scaffold_Prismata_App.ps1 -OptionalFolders @('tests/conformance') -WhatIf
Shows the operations for creating the conformant test folder without making changes.

.EXAMPLE
.\Scaffold_Prismata_App.ps1 -FilesToRemove @('docs/obsolete.md', 'evolution/old-note.md')
Removes only the listed files when they exist in the target directory.

.USAGE
RequiredFolders:
  @('agents', 'canonical', 'docs', 'evolution', 'tests', 'examples', 'templates', 'scripts')

OptionalFolders:
  @('tests/conformance', 'tests/non-conformance', 'tests/exploratory')

FilesToRemove:
  @('relative/path/to/file.md')

.NOTES
This script uses SupportsShouldProcess. Use -WhatIf to preview changes and -Confirm
to approve each operation interactively.
#>

[CmdletBinding(SupportsShouldProcess = $true)]
param(
    [string[]]$RequiredFolders = @(
        'agents',
        'canonical',
        'config',
        'docs',
        'evolution',
        'tests',
        'examples',
        'templates',
        'scripts',
        'src'
    ),

    [string[]]$OptionalFolders = @(
        'tests/conformance',
        'tests/non-conformance',
        'tests/exploratory'
    ),

    [string]$TargetDirectory = $PSScriptRoot,

    [string[]]$FilesToRemove = @()
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

function Test-SafeRelativePath {
    param([Parameter(Mandatory = $true)][string]$RelativePath)

    if ([string]::IsNullOrWhiteSpace($RelativePath)) {
        throw 'Folder and file paths cannot be empty.'
    }

    $normalized = $RelativePath.Replace('\', '/').TrimStart('/')
    if ($normalized -match '(^|/)\.\.(?:/|$)' -or [System.IO.Path]::IsPathRooted($RelativePath)) {
        throw "Unsafe relative path '$RelativePath'."
    }

    return $normalized
}

function New-SafeDirectory {
    param([Parameter(Mandatory = $true)][string]$RootDirectory,
          [Parameter(Mandatory = $true)][string]$RelativePath)

    $safeRelativePath = Test-SafeRelativePath -RelativePath $RelativePath
    $fullPath = Join-Path -Path $RootDirectory -ChildPath ($safeRelativePath.Replace('/', '\'))

    if (Test-Path -LiteralPath $fullPath) {
        if (-not (Get-Item -LiteralPath $fullPath -Force).PSIsContainer) {
            Write-Warning "Cannot create directory '$safeRelativePath': a file already exists at that location."
        }
        return
    }

    if ($PSCmdlet.ShouldProcess($fullPath, 'Create directory')) {
        New-Item -ItemType Directory -Path $fullPath -Force | Out-Null
        Write-Host "Created directory: $safeRelativePath"
    }
}

function New-SafeFile {
    param([Parameter(Mandatory = $true)][string]$RootDirectory,
          [Parameter(Mandatory = $true)][string]$RelativePath,
          [Parameter(Mandatory = $true)][string]$Content)

    $safeRelativePath = Test-SafeRelativePath -RelativePath $RelativePath
    $fullPath = Join-Path -Path $RootDirectory -ChildPath ($safeRelativePath.Replace('/', '\'))
    $parentPath = Split-Path -Parent $fullPath

    if (Test-Path -LiteralPath $fullPath) {
        Write-Verbose "Preserved existing file: $safeRelativePath"
        return
    }

    if ($PSCmdlet.ShouldProcess($fullPath, 'Create missing file')) {
        New-Item -ItemType Directory -Path $parentPath -Force | Out-Null
        [System.IO.File]::WriteAllText(
            $fullPath,
            $Content,
            [System.Text.UTF8Encoding]::new($false)
        )
        Write-Host "Created file: $safeRelativePath"
    }
}

$target = [System.IO.Path]::GetFullPath($TargetDirectory)
if (-not (Test-Path -LiteralPath $target)) {
    if ($PSCmdlet.ShouldProcess($target, 'Create target directory')) {
        New-Item -ItemType Directory -Path $target -Force | Out-Null
    }
}
elseif (-not (Get-Item -LiteralPath $target -Force).PSIsContainer) {
    throw "TargetDirectory '$TargetDirectory' exists but is not a directory."
}

# Canonical and evolution subfolders are always required by repository structure.
$requiredDirectories = @(
    $RequiredFolders
    'canonical/policies'
    'canonical/registries'
    'canonical/schemas'
    'evolution/kadd'
    'evolution/milestones'
    'evolution/proposals'
    'evolution/reviews'
    'evolution/findings'
    'evolution/change-requests'
    'evolution/experiments'
    'evolution/lessons'
    'evolution/research'
)

$directories = @($requiredDirectories + $OptionalFolders) |
    Where-Object { -not [string]::IsNullOrWhiteSpace($_) } |
    Select-Object -Unique

foreach ($directory in $directories) {
    New-SafeDirectory -RootDirectory $target -RelativePath $directory
}

# Required files are created only when absent.
New-SafeFile -RootDirectory $target -RelativePath 'README.md' -Content "# Prismata Application`r`n"
New-SafeFile -RootDirectory $target -RelativePath 'evolution/evolution-policy-readme.md' -Content "# Evolution Policy`r`n"

foreach ($file in $FilesToRemove) {
    $safeRelativePath = Test-SafeRelativePath -RelativePath $file
    $fullPath = Join-Path -Path $target -ChildPath ($safeRelativePath.Replace('/', '\'))

    if (-not (Test-Path -LiteralPath $fullPath)) {
        Write-Verbose "File already absent: $safeRelativePath"
        continue
    }

    $item = Get-Item -LiteralPath $fullPath -Force
    if ($item.PSIsContainer) {
        Write-Warning "Cannot remove '$safeRelativePath': it is a directory."
        continue
    }

    if ($PSCmdlet.ShouldProcess($fullPath, 'Remove file')) {
        Remove-Item -LiteralPath $fullPath -Force
        Write-Host "Removed file: $safeRelativePath"
    }
}
