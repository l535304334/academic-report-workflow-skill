<#
.SYNOPSIS
    Install or update the academic-report-workflow Skill into Antigravity's global skills directory.
.DESCRIPTION
    Performs a fast remote SHA check via git ls-remote (unless -LocalSource or -Force is specified),
    clones the repository from GitHub (or reads from -LocalSource), validates the Skill package,
    backs up any existing global installation with SHA-256 verification, copies the Skill files,
    and verifies byte-for-byte SHA-256 parity on the installed files.
#>
[CmdletBinding()]
param(
    [string]$RepoUrl = "https://github.com/l535304334/academic-report-workflow-skill.git",
    [string]$Branch = "main",
    [string]$TargetDir = (Join-Path $env:USERPROFILE ".gemini\config\skills\academic-report-workflow"),
    [string]$BackupRoot = (Join-Path $env:USERPROFILE ".gemini\config\skill-backups"),
    [string]$LocalSource = "",
    [switch]$Force
)

$ErrorActionPreference = "Stop"

function Get-RelativeFileHashes {
    param([Parameter(Mandatory = $true)][string]$RootDir)

    $resolvedRoot = (Resolve-Path -LiteralPath $RootDir).Path.TrimEnd('\', '/')
    $map = @{}
    $files = Get-ChildItem -LiteralPath $resolvedRoot -Recurse -File | Sort-Object FullName
    foreach ($file in $files) {
        $rel = $file.FullName.Substring($resolvedRoot.Length).TrimStart('\', '/') -replace '\\', '/'
        $map[$rel] = (Get-FileHash -LiteralPath $file.FullName -Algorithm SHA256).Hash
    }
    return $map
}

function Assert-DirectoryParity {
    param(
        [Parameter(Mandatory = $true)][string]$ExpectedDir,
        [Parameter(Mandatory = $true)][string]$ActualDir,
        [Parameter(Mandatory = $true)][string]$Label
    )

    $expected = Get-RelativeFileHashes -RootDir $ExpectedDir
    $actual = Get-RelativeFileHashes -RootDir $ActualDir

    $expectedKeys = @($expected.Keys | Sort-Object)
    $actualKeys = @($actual.Keys | Sort-Object)

    if (($expectedKeys -join "`n") -ne ($actualKeys -join "`n")) {
        throw "$Label file list mismatch. Expected $($expectedKeys.Count) files, found $($actualKeys.Count)."
    }

    foreach ($k in $expectedKeys) {
        if ($expected[$k] -ne $actual[$k]) {
            throw "$Label SHA-256 mismatch for '$k'."
        }
    }

    return $expectedKeys.Count
}

$tempCloneDir = $null
$sourceRoot = $null
$stateFile = Join-Path $BackupRoot "academic-report-workflow.sha"

try {
    if (-not [string]::IsNullOrWhiteSpace($LocalSource)) {
        if (-not (Test-Path -LiteralPath $LocalSource -PathType Container)) {
            throw "LocalSource directory not found: $LocalSource"
        }
        $sourceRoot = (Resolve-Path -LiteralPath $LocalSource).Path
    }
    else {
        $gitCmd = Get-Command git -ErrorAction SilentlyContinue
        if (-not $gitCmd) {
            throw "git command not found on PATH. Install Git or pass -LocalSource."
        }

        if (-not $Force -and (Test-Path -LiteralPath $stateFile -PathType Leaf) -and (Test-Path -LiteralPath (Join-Path $TargetDir "SKILL.md") -PathType Leaf)) {
            $installedSha = (Get-Content -LiteralPath $stateFile -Raw).Trim()
            $remoteLine = & git ls-remote $RepoUrl "refs/heads/$Branch" 2>$null
            if ($LASTEXITCODE -eq 0 -and $remoteLine) {
                $remoteSha = ($remoteLine -split '\s+')[0].Trim()
                if ($remoteSha -and ($remoteSha -eq $installedSha)) {
                    Write-Host "UP TO DATE: academic-report-workflow is already at $remoteSha (use -Force to reinstall)."
                    exit 0
                }
            }
        }

        $tempCloneDir = Join-Path ([System.IO.Path]::GetTempPath()) ("arw-skill-" + [Guid]::NewGuid().ToString("N"))
        Write-Host "Cloning $RepoUrl (branch: $Branch)..."
        & git -c core.autocrlf=false clone --depth 1 --branch $Branch $RepoUrl $tempCloneDir
        if ($LASTEXITCODE -ne 0) {
            throw "git clone failed with exit code $LASTEXITCODE."
        }
        $sourceRoot = $tempCloneDir
    }

    $sourceSkillDir = Join-Path $sourceRoot ".agents\skills\academic-report-workflow"
    $skillFile = Join-Path $sourceSkillDir "SKILL.md"
    if (-not (Test-Path -LiteralPath $skillFile -PathType Leaf)) {
        throw "Required SKILL.md not found at $skillFile"
    }
    foreach ($sub in @("references", "templates", "checklists")) {
        $subPath = Join-Path $sourceSkillDir $sub
        if (-not (Test-Path -LiteralPath $subPath -PathType Container)) {
            throw "Required subdirectory '$sub' missing in $sourceSkillDir"
        }
    }

    $validator = Join-Path $sourceRoot "scripts\validate_package.py"
    $pythonCmd = Get-Command python -ErrorAction SilentlyContinue
    if ($pythonCmd -and (Test-Path -LiteralPath $validator -PathType Leaf)) {
        Write-Host "Validating source package..."
        & $pythonCmd.Source $validator --root $sourceRoot
        if ($LASTEXITCODE -ne 0) {
            throw "Package validation failed with exit code $LASTEXITCODE."
        }
    }

    $sourceCommit = "N/A"
    if (Test-Path -LiteralPath (Join-Path $sourceRoot ".git")) {
        $gitCmd = Get-Command git -ErrorAction SilentlyContinue
        if ($gitCmd) {
            $shaOut = & git -C $sourceRoot rev-parse HEAD 2>$null
            if ($LASTEXITCODE -eq 0 -and -not [string]::IsNullOrWhiteSpace($shaOut)) {
                $sourceCommit = $shaOut.Trim()
            }
        }
    }

    $backupDir = $null
    if (Test-Path -LiteralPath $TargetDir) {
        if (-not (Test-Path -LiteralPath $BackupRoot)) {
            New-Item -ItemType Directory -Path $BackupRoot -Force | Out-Null
        }
        $stamp = Get-Date -Format "yyyyMMdd-HHmmss"
        $backupDir = Join-Path $BackupRoot "academic-report-workflow-$stamp"
        $suffix = 1
        while (Test-Path -LiteralPath $backupDir) {
            $backupDir = Join-Path $BackupRoot "academic-report-workflow-$stamp-$suffix"
            $suffix++
        }
        Write-Host "Backing up existing global skill to $backupDir..."
        New-Item -ItemType Directory -Path $backupDir -Force | Out-Null
        Copy-Item -Path (Join-Path $TargetDir "*") -Destination $backupDir -Recurse -Force
        $backedUpCount = Assert-DirectoryParity -ExpectedDir $TargetDir -ActualDir $backupDir -Label "Backup verification"
        Write-Host "Backup verified ($backedUpCount files)."

        Remove-Item -LiteralPath $TargetDir -Recurse -Force
    }

    New-Item -ItemType Directory -Path $TargetDir -Force | Out-Null
    Copy-Item -Path (Join-Path $sourceSkillDir "*") -Destination $TargetDir -Recurse -Force

    $installedCount = Assert-DirectoryParity -ExpectedDir $sourceSkillDir -ActualDir $TargetDir -Label "Global install verification"

    if ($sourceCommit -match '^[0-9a-f]{40}$') {
        if (-not (Test-Path -LiteralPath $BackupRoot)) {
            New-Item -ItemType Directory -Path $BackupRoot -Force | Out-Null
        }
        Set-Content -LiteralPath $stateFile -Value $sourceCommit -Encoding Ascii -NoNewline
    }

    Write-Host ""
    Write-Host "SUCCESS: Installed academic-report-workflow globally."
    Write-Host "  Target path : $TargetDir"
    Write-Host "  Files synced: $installedCount"
    Write-Host "  Source SHA  : $sourceCommit"
    if ($backupDir) {
        Write-Host "  Backup path : $backupDir"
    }
    Write-Host "  Next step   : Restart or reload Antigravity and verify in Customizations > Skills."
}
finally {
    if ($tempCloneDir -and (Test-Path -LiteralPath $tempCloneDir)) {
        Remove-Item -LiteralPath $tempCloneDir -Recurse -Force -ErrorAction SilentlyContinue
    }
}
