@echo off
setlocal
title Optimizing Windows

:: ===========================================================================
:: Administrator Elevation (standardized, XP -> 11)
:: `net session` returns 0 only when already elevated. On UAC systems we
:: relaunch via PowerShell's RunAs verb; a VBS ShellExecute "runas" fallback
:: covers machines without PowerShell.
:: ===========================================================================
net session >nul 2>&1
if %errorlevel% equ 0 goto :gotAdmin
echo Requesting administrator privileges...
if exist "%SystemRoot%\System32\WindowsPowerShell\v1.0\powershell.exe" (
    powershell -NoProfile -Command "Start-Process -FilePath '%~f0' -Verb RunAs"
) else (
    > "%temp%\ssp_elevate.vbs" echo Set U = CreateObject^("Shell.Application"^)
    >>"%temp%\ssp_elevate.vbs" echo U.ShellExecute "%~f0", "", "", "runas", 1
    cscript //nologo "%temp%\ssp_elevate.vbs" >nul 2>&1
    del "%temp%\ssp_elevate.vbs" >nul 2>&1
)
exit /b

:gotAdmin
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
set "_SPP_BATCH=%~f0"
powershell -NoProfile -Command "$raw = [IO.File]::ReadAllText($env:_SPP_BATCH); $marker = ':SPP_' + 'POWER_PLAN_SCRIPT'; $offset = $raw.LastIndexOf($marker); if ($offset -lt 0) { throw 'Power plan script marker not found.' }; & ([scriptblock]::Create($raw.Substring($offset + $marker.Length)))"
if errorlevel 1 echo WARNING: Some power plan changes could not be completed. Review the messages above.
set "_SPP_BATCH="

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

:SPP_POWER_PLAN_SCRIPT
# PowerShell payload: CMD exits before reaching this section.
$ErrorActionPreference = 'Stop'
$script:planErrors = $false
$guidPattern = '[0-9a-fA-F]{8}-(?:[0-9a-fA-F]{4}-){3}[0-9a-fA-F]{12}'
$folder = [IO.Path]::GetDirectoryName($env:_SPP_BATCH)
$ultimateGuid = 'e9a42b02-d5df-448d-aa00-03f14749eb61'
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
    $newGuid = [guid]::NewGuid().ToString()
    try {
        if ($SourceGuid) {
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
        try { Remove-InactivePlan -Guid $newGuid } catch { Write-Warning $_.Exception.Message }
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

try {
    $ultra = @(Install-PerformancePlan -Name 'Ultra Performance' -File (Join-Path $folder 'UPC.pow'))
    $highest = @(Install-PerformancePlan -Name 'Highest Performance' -File (Join-Path $folder 'HPC.pow'))
    $ultimate = @(Install-PerformancePlan -Name 'Ultimate Performance' -SourceGuid $ultimateGuid)

    # Prefer Highest Performance if the active scheme must be switched.
    # Only clean up canonical built-in GUIDs, not unrelated custom plans
    # which happen to have the same display names.
    $installed = @(Get-InstalledPlans)
    $targets = @($highest + $ultra + $ultimate | Where-Object {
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
