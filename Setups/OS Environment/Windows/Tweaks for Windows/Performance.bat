@echo off
setlocal DisableDelayedExpansion
set "UPC_BATCH_FILE=%~f0"
set "UPC_IMPORT_ONLY=0"
if /i "%~1"=="-ImportOnly" set "UPC_IMPORT_ONLY=1"
"%SystemRoot%\System32\WindowsPowerShell\v1.0\powershell.exe" -NoLogo -NoProfile -NonInteractive -Command "$ErrorActionPreference='Stop'; try { $path=$env:UPC_BATCH_FILE; $parts=[IO.File]::ReadAllText($path) -split '(?m)^:UPC_POWERSHELL\r?$',2; if ($parts.Count -ne 2) { throw 'The embedded Ultra Performance importer is missing.' }; & ([scriptblock]::Create($parts[1])) -BatchPath $path -ImportOnly:($env:UPC_IMPORT_ONLY -eq '1'); exit 0 } catch { [Console]::Error.WriteLine($_.Exception.Message); exit 1 }"
exit /b %errorlevel%

:UPC_POWERSHELL
# The batch section exits before CMD reaches the embedded importer.
[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)][string]$BatchPath,
    [switch]$ImportOnly
)

$ErrorActionPreference = 'Stop'
$powercfg = Join-Path $env:SystemRoot 'System32\powercfg.exe'
$powerFile = Join-Path ([IO.Path]::GetDirectoryName($BatchPath)) 'UPC.pow'
$processor = '54533251-82be-4824-96c1-47b60b740d00'
$noSubgroup = 'fea3413e-7e05-4911-9a71-700331f1c294'
$definitions = "HKLM:\SYSTEM\CurrentControlSet\Control\Power\PowerSettings\$processor"
$schemes = 'SYSTEM\CurrentControlSet\Control\Power\User\PowerSchemes'
$thresholds = [ordered]@{
    HETEROINCREASETHRESHOLD = 'b000397d-9b0b-483d-98c9-692a6060cfbf'
    HETERODECREASETHRESHOLD = 'f8861c27-95e7-475c-865b-13c0cb3f9d6b'
}

function Invoke-PowerCfg([string[]]$Arguments) {
    $output = @(& $powercfg @Arguments 2>&1)
    if ($LASTEXITCODE -ne 0) {
        throw "PowerCfg $($Arguments[0]) failed. $($output -join ' ')"
    }
    $output
}

function Get-ActiveScheme {
    $output = (Invoke-PowerCfg @('/getactivescheme')) -join ' '
    $match = [regex]::Match($output, '(?i)[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}')
    if (!$match.Success) { throw 'Unable to identify the active power plan.' }
    $match.Value
}

function Convert-PowerIndex($Value) {
    if ($Value -is [byte[]] -and $Value.Length -eq 4) {
        return [BitConverter]::ToUInt32($Value, 0)
    }
    if ($Value -is [int]) {
        return [BitConverter]::ToUInt32([BitConverter]::GetBytes($Value), 0)
    }
    if ($Value -is [uint32]) { return $Value }
    throw 'Unexpected format for a stored power index.'
}

function Read-PowerIndexes($Key, [string]$Prefix, [hashtable]$Indexes) {
    foreach ($side in @('AC', 'DC')) {
        $value = $Key.GetValue($side + 'SettingIndex', $null)
        if ($null -ne $value) {
            $path = if ($Prefix.Contains('/')) { $Prefix } else { "$noSubgroup/$Prefix" }
            $Indexes["$path/$side"] = Convert-PowerIndex $value
        }
    }
    foreach ($name in $Key.GetSubKeyNames()) {
        $child = $Key.OpenSubKey($name)
        try {
            $path = if ($Prefix) { "$Prefix/$name" } else { $name }
            Read-PowerIndexes $child $path $Indexes
        } finally {
            $child.Dispose()
        }
    }
}

function Read-UltraIndexes([string]$SchemeGuid) {
    $key = [Microsoft.Win32.Registry]::LocalMachine.OpenSubKey("$schemes\$SchemeGuid")
    if (!$key) { throw "Power plan $SchemeGuid was not found." }
    try {
        if ($key.GetValue('FriendlyName') -ne 'Ultra Performance') { return $null }
        $values = @{}
        Read-PowerIndexes $key '' $values
        return $values
    } finally {
        $key.Dispose()
    }
}

if (!(Test-Path -LiteralPath $powerFile -PathType Leaf)) {
    throw 'Place UPC.pow beside Performance.bat before running it.'
}

$identity = [Security.Principal.WindowsIdentity]::GetCurrent()
$isAdmin = [Security.Principal.WindowsPrincipal]::new($identity).IsInRole(
    [Security.Principal.WindowsBuiltInRole]::Administrator
)
if (!$isAdmin) {
    $quotedPath = "'" + $BatchPath.Replace("'", "''") + "'"
    $switchText = if ($ImportOnly) { '-ImportOnly' } else { '' }
    $command = @'
$ErrorActionPreference = 'Stop'
try {
    $path = __UPC_PATH__
    $parts = [IO.File]::ReadAllText($path) -split '(?m)^:UPC_POWERSHELL\r?$', 2
    if ($parts.Count -ne 2) { throw 'The embedded Ultra Performance importer is missing.' }
    & ([scriptblock]::Create($parts[1])) -BatchPath $path __UPC_SWITCH__
    exit 0
} catch {
    [Console]::Error.WriteLine($_.Exception.Message)
    exit 1
}
'@
    # Encode the command so spaces and apostrophes in the batch path survive elevation.
    $arguments = $command.Replace('__UPC_SWITCH__', $switchText).Replace('__UPC_PATH__', $quotedPath)
    $encoded = [Convert]::ToBase64String([Text.Encoding]::Unicode.GetBytes($arguments))
    $elevated = Start-Process -FilePath (Join-Path $PSHOME 'powershell.exe') -ArgumentList @(
        '-NoLogo', '-NoProfile', '-NonInteractive', '-EncodedCommand', $encoded
    ) -Verb RunAs -WindowStyle Hidden -Wait -PassThru
    if ($elevated.ExitCode -ne 0) {
        throw "Ultra Performance import failed. Run this batch from an elevated terminal to see the error."
    }
    return
}

$previous = Get-ActiveScheme
$imported = [guid]::NewGuid().ToString()
$created = [Collections.Generic.List[string]]::new()
$slots = @{}

try {
    foreach ($alias in $thresholds.Keys) {
        $guid = $thresholds[$alias]
        $parent = Join-Path $definitions $guid
        if (!(Test-Path -LiteralPath $parent -PathType Container)) {
            Write-Warning "$alias is unavailable on this Windows installation. Its index will remain stored in the imported plan."
            continue
        }

        # The export references preset 0. Search for the same payload before creating a preset.
        $freeIndex = $null
        foreach ($index in 0..9) {
            $path = Join-Path $parent "$index"
            if (Test-Path -LiteralPath $path) {
                $value = Get-ItemPropertyValue -LiteralPath $path -Name SettingValue -ErrorAction SilentlyContinue
                if ($null -ne $value -and (Convert-PowerIndex $value) -eq 0) {
                    $slots[$guid] = $index
                    break
                }
            } elseif ($null -eq $freeIndex) {
                $freeIndex = $index
            }
        }
        if ($slots.ContainsKey($guid)) { continue }
        if ($null -eq $freeIndex) {
            throw "No compatible or free preset ID in 0 through 9 for $alias."
        }

        $path = Join-Path $parent "$freeIndex"
        New-Item -Path $path | Out-Null
        $created.Add($path)
        New-ItemProperty -LiteralPath $path -Name SettingValue -PropertyType DWord -Value 0 | Out-Null
        New-ItemProperty -LiteralPath $path -Name FriendlyName -PropertyType String -Value '0% for all class 1 thresholds' | Out-Null
        New-ItemProperty -LiteralPath $path -Name Description -PropertyType String -Value 'All four class 1 threshold fields are 0 percent.' | Out-Null
        $slots[$guid] = $freeIndex
    }

    Invoke-PowerCfg @('/import', $powerFile, $imported) | Out-Null
    foreach ($guid in $slots.Keys) {
        $index = $slots[$guid]
        if ($index -ne 0) {
            Invoke-PowerCfg @('/setacvalueindex', $imported, $processor, $guid, "$index") | Out-Null
            Invoke-PowerCfg @('/setdcvalueindex', $imported, $processor, $guid, "$index") | Out-Null
        }
    }

    $indexes = Read-UltraIndexes $imported
    if ($null -eq $indexes) { throw 'UPC.pow did not contain the expected Ultra Performance plan.' }

    $pairs = @($indexes.Keys | Where-Object { $_.EndsWith('/AC') })
    if ($pairs.Count -ne 149 -or $indexes.Count -ne 298) {
        throw "Expected 149 AC/DC pairs in the imported plan, found $($pairs.Count) AC values and $($indexes.Count) total indexes."
    }
    foreach ($ac in $pairs) {
        $dc = $ac.Substring(0, $ac.Length - 2) + 'DC'
        if (!$indexes.ContainsKey($dc) -or $indexes[$ac] -ne $indexes[$dc]) {
            throw "Imported AC and DC values differ at $ac."
        }
    }
    foreach ($guid in $slots.Keys) {
        $index = $slots[$guid]
        $actual = Get-ItemPropertyValue -LiteralPath (Join-Path $definitions "$guid\$index") -Name SettingValue
        if ($indexes["$processor/$guid/AC"] -ne $index -or (Convert-PowerIndex $actual) -ne 0) {
            throw "The all-zero preset did not verify for $guid."
        }
    }

    $selected = $imported
    if (!$ImportOnly) {
        if ((Get-ActiveScheme) -ne $previous) { throw 'The active power plan changed during import.' }
        $current = Read-UltraIndexes $previous
        $same = $null -ne $current -and $current.Count -eq $indexes.Count
        if ($same) {
            foreach ($slot in $indexes.Keys) {
                if (!$current.ContainsKey($slot) -or $current[$slot] -ne $indexes[$slot]) {
                    $same = $false
                    break
                }
            }
        }
        if ($same) {
            # Reuse an identical active plan and remove only the temporary copy from this run.
            Invoke-PowerCfg @('/delete', $imported) | Out-Null
            $selected = $previous
        } else {
            Invoke-PowerCfg @('/setactive', $imported) | Out-Null
        }
        if ((Get-ActiveScheme) -ne $selected) { throw 'Unable to verify activation of Ultra Performance.' }
    }
} catch {
    $failure = $_
    try {
        if ((Get-ActiveScheme) -eq $imported) {
            Invoke-PowerCfg @('/setactive', $previous) | Out-Null
        }
        if (Test-Path -LiteralPath "HKLM:\$schemes\$imported") {
            Invoke-PowerCfg @('/delete', $imported) | Out-Null
        }
        foreach ($path in $created) {
            if ((Test-Path -LiteralPath $path) -and @(Get-ChildItem -LiteralPath $path).Count -eq 0) {
                Remove-Item -LiteralPath $path
            }
        }
    } catch {
        Write-Warning "Cleanup failed. Review the newly imported scheme $imported. $($_.Exception.Message)"
    }
    throw $failure
}

[pscustomobject]@{
    Name = 'Ultra Performance'
    Guid = $selected
    MatchingAcDcPairs = $pairs.Count
    Active = (Get-ActiveScheme) -eq $selected
}
