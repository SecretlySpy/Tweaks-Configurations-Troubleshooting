@echo off
setlocal DisableDelayedExpansion
title Optimizing Windows
set "_SPP_BATCH=%~f0"
set "_SPP_IMPORT_ONLY="
if /i "%~1"=="-ImportOnly" set "_SPP_IMPORT_ONLY=-ImportOnly"

:: ===========================================================================
:: Administrator Elevation (standardized, XP -> 11)
:: `net session` returns 0 only when already elevated. On UAC systems we
:: relaunch via PowerShell's RunAs verb; a VBS ShellExecute "runas" fallback
:: covers machines without PowerShell.
:: ===========================================================================
set "_SPP_POWERSHELL=%SystemRoot%\System32\WindowsPowerShell\v1.0\powershell.exe"
net session >nul 2>&1
if %errorlevel% equ 0 goto :gotAdmin
if exist "%_SPP_POWERSHELL%" (
    "%_SPP_POWERSHELL%" -NoProfile -NonInteractive -Command "if (([Security.Principal.WindowsPrincipal] [Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)) { exit 0 }; exit 1"
    if not errorlevel 1 goto :gotAdmin
)

echo Requesting administrator privileges...
if exist "%_SPP_POWERSHELL%" (
    "%_SPP_POWERSHELL%" -NoProfile -Command "$ErrorActionPreference = 'Stop'; try { $quote = [string][char]34; $batchCommand = $quote + $quote + $env:_SPP_BATCH + $quote; if ($env:_SPP_IMPORT_ONLY) { $batchCommand += ' -ImportOnly' }; $batchCommand += $quote; $launch = @{ FilePath = (Join-Path $env:SystemRoot 'System32\cmd.exe'); ArgumentList = @('/d', '/v:off', '/s', '/c', $batchCommand); Verb = 'RunAs' }; if ($env:_SPP_IMPORT_ONLY) { $child = Start-Process @launch -Wait -PassThru; exit $child.ExitCode }; Start-Process @launch } catch { [Console]::Error.WriteLine($_.Exception.Message); exit 1 }"
) else (
    > "%temp%\ssp_elevate.vbs" echo Set U = CreateObject^("Shell.Application"^)
    >>"%temp%\ssp_elevate.vbs" echo U.ShellExecute "%~f0", "%_SPP_IMPORT_ONLY%", "", "runas", 1
    cscript //nologo "%temp%\ssp_elevate.vbs" >nul 2>&1
    del "%temp%\ssp_elevate.vbs" >nul 2>&1
)
exit /b %errorlevel%

:gotAdmin
if defined _SPP_IMPORT_ONLY goto :importOnly
cd /d "%~dp0"

:: ===========================================================================
:: Windows 10+ guard
:: This script relies on features that do not exist before Windows 10:
:: `pnputil /disable-device` (10 2004+), the Ultimate Performance power scheme
:: (10 1803+), Modern Standby / PlatformAoAcOverride, and StorPort HMB tuning.
:: Refuse cleanly on older Windows instead of emitting a cascade of errors.
:: ===========================================================================
set "_maj=0"
for /f "tokens=2 delims=[]" %%i in ('ver') do set "_v=%%i"
for /f "tokens=2 delims=. " %%a in ("%_v%") do set "_maj=%%a"
if %_maj% LSS 10 (
    echo.
    echo   This performance script requires Windows 10 or later.
    echo   Detected major version %_maj%. No changes have been made.
    echo.
    pause
    exit /b 1
)

:: ============================================================
:: Disable all Device Manager power management.
:: Try the modern CIM cmdlet first; fall back to WMI (Get-WmiObject)
:: if CIM is unavailable for any reason.
:: ============================================================
echo [*] Disabling Device Manager power management...
powershell -NoProfile -ExecutionPolicy Bypass -Command "try { Get-CimInstance -ClassName MSPower_DeviceEnable -Namespace root/WMI -ErrorAction Stop | Set-CimInstance -Property @{Enable=$false} } catch { Get-WmiObject -Class MSPower_DeviceEnable -Namespace root/WMI | ForEach-Object { $_.Enable = $false; $_.Put() | Out-Null } }"

:: ============================================================
:: Disable the Intel Dynamic Platform and Thermal Framework (DPTF).
:: Errors are suppressed: not every device ID exists on every machine.
:: ============================================================
echo [*] Disabling Intel DPTF devices (absent IDs are skipped)...
PNPUTIL /disable-device /deviceid "*INT3400" >nul 2>&1
PNPUTIL /disable-device /deviceid "*INT3402" >nul 2>&1
PNPUTIL /disable-device /deviceid "*INT3403" >nul 2>&1
PNPUTIL /disable-device /deviceid "*INT3404" >nul 2>&1
PNPUTIL /disable-device /deviceid "*INT3407" >nul 2>&1
PNPUTIL /disable-device /deviceid "*INT3409" >nul 2>&1
PNPUTIL /disable-device /deviceid "*INTC1040" >nul 2>&1
PNPUTIL /disable-device /deviceid "*INTC1041" >nul 2>&1
PNPUTIL /disable-device /deviceid "*INTC1043" >nul 2>&1
PNPUTIL /disable-device /deviceid "*INTC1044" >nul 2>&1
PNPUTIL /disable-device /deviceid "*INTC1045" >nul 2>&1
PNPUTIL /disable-device /deviceid "*INTC1046" >nul 2>&1
PNPUTIL /disable-device /deviceid "*INTC10A0" >nul 2>&1
PNPUTIL /disable-device /deviceid "*INTC10A1" >nul 2>&1
PNPUTIL /disable-device /deviceid "PCI\VEN_8086&DEV_1603&CC_1180" >nul 2>&1
PNPUTIL /disable-device /deviceid "PCI\VEN_8086&DEV_1903&CC_1180" >nul 2>&1
PNPUTIL /disable-device /deviceid "PCI\VEN_8086&DEV_461D&CC_1180" >nul 2>&1
PNPUTIL /disable-device /deviceid "PCI\VEN_8086&DEV_8A03&CC_1180" >nul 2>&1
PNPUTIL /disable-device /deviceid "PCI\VEN_8086&DEV_9A03&CC_1180" >nul 2>&1
PNPUTIL /disable-device /deviceid "PCI\VEN_8086&DEV_9C24&CC_1180" >nul 2>&1
PNPUTIL /disable-device /deviceid "PCI\VEN_8086&DEV_A131&CC_1180" >nul 2>&1
PNPUTIL /disable-device /deviceid "PCI\VEN_8086&DEV_A71D&CC_1180" >nul 2>&1

:: ============================================================
:: Disable telemetry (DiagTrack) service.
:: ============================================================
echo [*] Disabling telemetry (DiagTrack) service...
sc config DiagTrack start= disabled >nul 2>&1
sc stop DiagTrack >nul 2>&1

:: ============================================================
:: Optimize the TCP/IP stack.
:: ============================================================
echo [*] Applying network optimizations...
netsh int tcp set global chimney=enabled >nul 2>&1
netsh int tcp set heuristics disabled >nul 2>&1
netsh int tcp set global autotuninglevel=normal >nul 2>&1
netsh int tcp set global rss=enabled >nul 2>&1
netsh int tcp set global rsc=enabled >nul 2>&1
netsh int tcp set global ecncapability=enabled >nul 2>&1
netsh int tcp set supplemental custom congestionprovider=ctcp >nul 2>&1
reg add "HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows\Psched" /v NonBestEffortLimit /t REG_DWORD /d 0 /f >nul 2>&1

:: ============================================================
:: Install or replace power plans, then remove Windows defaults.
:: The PowerShell section at the end of this file handles GUIDs,
:: confirmation, active-plan switching and verification.
:: ============================================================
echo [*] Checking installed power plans...
call :runPowerPlans
if errorlevel 1 echo WARNING: Some power plan changes could not be completed. Review the messages above.

:: ============================================================
:: Remove the High Precision Event Timer (HPET) / dynamic tick.
:: ============================================================
echo [*] Adjusting platform timers (HPET / dynamic tick)...
bcdedit /deletevalue useplatformclock >nul 2>&1
bcdedit /set disabledynamictick yes >nul 2>&1

:: ============================================================
:: Disable Modern Standby (AoAc).
:: ============================================================
echo [*] Disabling Modern Standby...
reg add "HKLM\System\CurrentControlSet\Control\Power" /v PlatformAoAcOverride /t REG_DWORD /d 0 /f >nul 2>&1

:: ============================================================
:: Restore the classic (Windows 10) context menu on Windows 11.
:: ============================================================
echo [*] Setting classic context menu...
reg add "HKCU\Software\Classes\CLSID\{86ca1aa0-34aa-4e8b-a509-50c905bae2a2}\InprocServer32" /f /ve >nul 2>&1

:: ============================================================
:: Ensure AVX is enabled (clear xsavedisable).
:: ============================================================
echo [*] Ensuring AVX is enabled...
bcdedit /set xsavedisable 0 >nul 2>&1

echo.
echo Press any key to import the registry tweak packs...
pause

:: ============================================================
:: Import registry tweak packs (relative to this script's folder).
:: ============================================================
echo [*] Importing "Registry Tweaks to Make Windows Faster.reg"...
regedit /s "%~dp0Registry Tweaks to Make Windows Faster.reg"
echo [*] Importing "TakeControl.reg"...
regedit /s "%~dp0TakeControl.reg"

:: ============================================================
:: Apply the NVMe Host Memory Buffer tweak. We are already elevated,
:: so call the PowerShell script directly (no second RunAs prompt).
:: ============================================================
if exist "%~dp0Force HMB to use 64 MB.ps1" (
    echo [*] Applying "Force HMB to use 64 MB.ps1"...
    powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0Force HMB to use 64 MB.ps1"
) else (
    echo WARNING: "Force HMB to use 64 MB.ps1" not found. Skipping.
)

:: Re-enable TRIM notifications (undo any prior DisableDeleteNotify=1).
fsutil behavior set DisableDeleteNotify 0 >nul 2>&1

echo.
echo ============================================================
echo Performance tweaks have been applied.
echo Please restart your computer for all changes to take effect.
echo ============================================================
echo.
pause
exit /b

:importOnly
call :runPowerPlans
exit /b %errorlevel%

:runPowerPlans
"%_SPP_POWERSHELL%" -NoProfile -Command "$ErrorActionPreference = 'Stop'; try { $parts = [IO.File]::ReadAllText($env:_SPP_BATCH) -split '(?m)^:SPP_POWER_PLAN_SCRIPT\r?$', 2; if ($parts.Count -ne 2) { throw 'Embedded power plan script marker not found.' }; & ([scriptblock]::Create($parts[1])) -ImportOnly:([bool]$env:_SPP_IMPORT_ONLY) } catch { [Console]::Error.WriteLine($_.Exception.Message); exit 1 }"
exit /b %errorlevel%

:SPP_POWER_PLAN_SCRIPT
# PowerShell payload. CMD exits before reaching this section.
param([switch]$ImportOnly)

$ErrorActionPreference = 'Stop'
$script:planErrors = $false
$guidPattern = '[0-9a-fA-F]{8}-(?:[0-9a-fA-F]{4}-){3}[0-9a-fA-F]{12}'
$folder = [IO.Path]::GetDirectoryName($env:_SPP_BATCH)
$ultimateGuid = 'e9a42b02-d5df-448d-aa00-03f14749eb61'
$ultraFile = Join-Path $folder 'UPC.pow'
$processor = '54533251-82be-4824-96c1-47b60b740d00'
$noSubgroup = 'fea3413e-7e05-4911-9a71-700331f1c294'
$definitions = "HKLM:\SYSTEM\CurrentControlSet\Control\Power\PowerSettings\$processor"
$schemes = 'SYSTEM\CurrentControlSet\Control\Power\User\PowerSchemes'
$thresholds = [ordered]@{
    HETEROINCREASETHRESHOLD = 'b000397d-9b0b-483d-98c9-692a6060cfbf'
    HETERODECREASETHRESHOLD = 'f8861c27-95e7-475c-865b-13c0cb3f9d6b'
}
$defaults = [ordered]@{
    '381b4222-f694-41f0-9685-ff5bb260df2e' = 'Balanced'
    '8c5e7fda-e8bf-4a96-9a85-a6e23a8c635c' = 'High Performance'
    'a1841308-3541-4fab-bc81-f71556f20b4a' = 'Power Saver'
}

function Invoke-PowerCfg {
    param([string[]]$Arguments)
    $output = & "$env:SystemRoot\System32\powercfg.exe" @Arguments 2>&1
    if ($LASTEXITCODE -ne 0) {
        throw ("powercfg {0} failed: {1}" -f ($Arguments -join ' '), ($output -join ' '))
    }
    $output
}

function Get-InstalledPlans {
    $lines = Invoke-PowerCfg -Arguments @('/list')
    $plans = @(foreach ($line in $lines) {
        $match = [regex]::Match([string]$line, "($guidPattern)\s*\((.*)\)\s*\*?\s*$")
        if ($match.Success) {
            [pscustomobject]@{ Guid = $match.Groups[1].Value; Name = $match.Groups[2].Value }
        } elseif ([regex]::IsMatch([string]$line, $guidPattern)) {
            throw 'Unable to parse an installed power plan. No plans will be deleted.'
        }
    })
    if ($plans.Count -eq 0) { throw 'No installed power plans could be verified.' }
    $plans
}

function Get-ActivePlanGuid {
    $output = (Invoke-PowerCfg -Arguments @('/getactivescheme')) -join ' '
    $match = [regex]::Match($output, $guidPattern)
    if (-not $match.Success) { throw 'Unable to verify the active power plan.' }
    $match.Value
}

function Set-VerifiedActivePlan {
    param([string]$Guid)
    Invoke-PowerCfg -Arguments @('/setactive', $Guid) | Out-Null
    if ((Get-ActivePlanGuid) -ne $Guid) { throw "Could not activate power plan $Guid." }
}

function Remove-InactivePlan {
    param([string]$Guid)
    $plans = @(Get-InstalledPlans)
    if ($plans.Guid -notcontains $Guid) { return }
    if ($plans.Count -le 1 -or (Get-ActivePlanGuid) -eq $Guid) {
        throw "Refusing to delete an active or last remaining plan: $Guid."
    }
    Invoke-PowerCfg -Arguments @('/delete', $Guid) | Out-Null
    if (@(Get-InstalledPlans).Guid -contains $Guid) { throw "Power plan $Guid was not removed." }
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

function Import-VerifiedUltraPlan {
    param([string]$File, [string]$PlanGuid, [Collections.Generic.List[string]]$CreatedPresets)

    if (!(Test-Path -LiteralPath $File -PathType Leaf)) {
        throw "Power plan file not found: $File"
    }

    $slots = @{}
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
        $CreatedPresets.Add($path)
        New-ItemProperty -LiteralPath $path -Name SettingValue -PropertyType DWord -Value 0 | Out-Null
        New-ItemProperty -LiteralPath $path -Name FriendlyName -PropertyType String -Value '0% for all class 1 thresholds' | Out-Null
        New-ItemProperty -LiteralPath $path -Name Description -PropertyType String -Value 'All four class 1 threshold fields are 0 percent.' | Out-Null
        $slots[$guid] = $freeIndex
    }

    Invoke-PowerCfg @('/import', $File, $PlanGuid) | Out-Null
    foreach ($guid in $slots.Keys) {
        $index = $slots[$guid]
        if ($index -ne 0) {
            Invoke-PowerCfg @('/setacvalueindex', $PlanGuid, $processor, $guid, "$index") | Out-Null
            Invoke-PowerCfg @('/setdcvalueindex', $PlanGuid, $processor, $guid, "$index") | Out-Null
        }
    }

    $indexes = Read-UltraIndexes $PlanGuid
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

    return $pairs.Count
}

function Undo-PlanImport {
    param([string]$Guid, [string]$Previous, [Collections.Generic.List[string]]$CreatedPresets)

    try {
        if ((Get-ActivePlanGuid) -eq $Guid) {
            Set-VerifiedActivePlan -Guid $Previous
        }
        Remove-InactivePlan -Guid $Guid
        foreach ($path in $CreatedPresets) {
            if ((Test-Path -LiteralPath $path) -and @(Get-ChildItem -LiteralPath $path).Count -eq 0) {
                Remove-Item -LiteralPath $path
            }
        }
    } catch {
        Write-Warning "Could not fully roll back the new plan $($Guid): $($_.Exception.Message)"
    }
}

function Install-PerformancePlan {
    param([string]$Name, [string]$File, [string]$SourceGuid)

    $existing = @(Get-InstalledPlans | Where-Object {
        $_.Name -eq $Name -or ($SourceGuid -and $_.Guid -eq $SourceGuid)
    })
    if ($existing.Count -gt 0) {
        Write-Host ("[!] {0} already exists ({1} installed copy/copies)." -f $Name, $existing.Count)
        $answer = Read-Host "Replace existing $Name plan(s)? (Y/N, default N)"
        if ($answer -notmatch '^(y|yes)$') {
            Write-Host "[SKIP] Keeping existing $Name plan(s)."
            return $existing.Guid
        }
    }

    # Stage a fresh plan first. Do not delete old copies until the new GUID
    # and name are verified. This also handles previously imported duplicates.
    $previous = Get-ActivePlanGuid
    $newGuid = [guid]::NewGuid().ToString()
    $createdPresets = [Collections.Generic.List[string]]::new()
    try {
        if ($Name -eq 'Ultra Performance') {
            Import-VerifiedUltraPlan -File $File -PlanGuid $newGuid -CreatedPresets $createdPresets | Out-Null
        } elseif ($SourceGuid) {
            Invoke-PowerCfg -Arguments @('/duplicatescheme', $SourceGuid, $newGuid) | Out-Null
            # Give the new plan a consistent name, even on localized Windows.
            Invoke-PowerCfg -Arguments @('/changename', $newGuid, $Name) | Out-Null
        } else {
            if (-not (Test-Path -LiteralPath $File -PathType Leaf)) {
                throw "Power plan file not found: $File"
            }
            Invoke-PowerCfg -Arguments @('/import', $File, $newGuid) | Out-Null
        }
        $verified = @(Get-InstalledPlans | Where-Object { $_.Guid -eq $newGuid -and $_.Name -eq $Name })
        if ($verified.Count -ne 1) { throw "New $Name plan could not be verified." }

        if ($existing.Guid -contains (Get-ActivePlanGuid)) {
            Set-VerifiedActivePlan -Guid $newGuid
        }
    } catch {
        $script:planErrors = $true
        Write-Warning ("Could not install/activate {0}: {1}. Existing plans were not deleted." -f $Name, $_.Exception.Message)
        # A failed import or rename can leave a partial new plan.
        Undo-PlanImport -Guid $newGuid -Previous $previous -CreatedPresets $createdPresets
        return $existing.Guid
    }

    foreach ($old in $existing) {
        try {
            Remove-InactivePlan -Guid $old.Guid
            Write-Host "[REMOVED] Previous $Name plan: $($old.Guid)"
        } catch {
            $script:planErrors = $true
            Write-Warning ("Could not remove previous {0} plan: {1}" -f $Name, $_.Exception.Message)
        }
    }
    Write-Host "[OK] $Name installed."
    $newGuid
}

if ($ImportOnly) {
    $previous = Get-ActivePlanGuid
    $newGuid = [guid]::NewGuid().ToString()
    $createdPresets = [Collections.Generic.List[string]]::new()
    try {
        $pairs = Import-VerifiedUltraPlan -File $ultraFile -PlanGuid $newGuid -CreatedPresets $createdPresets
        [pscustomobject]@{
            Name = 'Ultra Performance'
            Guid = $newGuid
            MatchingAcDcPairs = $pairs
            Active = $false
        }
    } catch {
        $failure = $_
        Undo-PlanImport -Guid $newGuid -Previous $previous -CreatedPresets $createdPresets
        throw $failure
    }
    return
}

try {
    $ultra = @(Install-PerformancePlan -Name 'Ultra Performance' -File $ultraFile)
    $highest = @(Install-PerformancePlan -Name 'Highest Performance' -File (Join-Path $folder 'HPC.pow'))
    $ultimate = @(Install-PerformancePlan -Name 'Ultimate Performance' -SourceGuid $ultimateGuid)

    # Try Ultra Performance first when switching away from a Windows default.
    # Only clean up canonical built-in GUIDs, not unrelated custom plans
    # which happen to have the same display names.
    $installed = @(Get-InstalledPlans)
    $targets = @($ultra + $highest + $ultimate | Where-Object {
        $_ -and $installed.Guid -contains $_ -and -not $defaults.Contains($_)
    } | Select-Object -Unique)
    if ($targets.Count -eq 0) { throw 'No verified performance plan is available; default plans are preserved.' }

    if ($defaults.Contains((Get-ActivePlanGuid))) {
        $switched = $false
        foreach ($target in $targets) {
            try {
                Set-VerifiedActivePlan -Guid $target
                $switched = $true
                break
            } catch {
                Write-Warning $_.Exception.Message
            }
        }
        if (-not $switched) { throw 'Could not activate a performance plan; default plans are preserved.' }
    }

    foreach ($entry in $defaults.GetEnumerator()) {
        try {
            if (@(Get-InstalledPlans).Guid -contains $entry.Key) {
                Remove-InactivePlan -Guid $entry.Key
                Write-Host "[REMOVED] $($entry.Value)"
            } else {
                Write-Host "[SKIP] $($entry.Value) is not installed."
            }
        } catch {
            $script:planErrors = $true
            Write-Warning ("Could not remove {0}: {1}" -f $entry.Value, $_.Exception.Message)
        }
    }
} catch {
    $script:planErrors = $true
    Write-Warning $_.Exception.Message
}
if ($script:planErrors) { exit 1 }
exit 0
