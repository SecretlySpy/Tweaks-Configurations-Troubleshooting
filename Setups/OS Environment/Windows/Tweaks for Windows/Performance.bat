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
fsutil dirty query %SystemDrive% >nul 2>&1
if not errorlevel 1 goto :gotAdmin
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
cd /d "%~dp0"
if errorlevel 1 exit /b 1
set "_maj=0"
set "_min=0"
set "_v="
for /f "tokens=2 delims=[]" %%i in ('ver') do set "_v=%%i"
for /f "tokens=2,3 delims=. " %%a in ("%_v%") do (
    set "_maj=%%a"
    set "_min=%%b"
)
if %_maj% LSS 5 (
    echo Windows XP or later is required.
    exit /b 1
)

set "_SPP_MODERN_PS="
if %_maj% GEQ 6 if exist "%_SPP_POWERSHELL%" (
    "%_SPP_POWERSHELL%" -NoProfile -NonInteractive -Command "if ($PSVersionTable.PSVersion.Major -lt 5) { exit 1 }"
    if not errorlevel 1 set "_SPP_MODERN_PS=1"
)
if defined _SPP_IMPORT_ONLY goto :importOnly

call :devicePower
call :dptf
call :telemetry
call :network
call :powerPlans
call :boot
call :platform

echo.
echo Press any key to apply the registry tweaks...
pause
call :registryPacks
call :hmb
call :trim

echo.
echo ============================================================
echo Performance tweak run finished. Review any SKIP or WARNING messages.
echo Restart Windows for settings that require it to take effect.
echo ============================================================
echo.
pause
exit /b 0

:devicePower
echo [*] Disabling Device Manager power management...
if defined _SPP_MODERN_PS (
    "%_SPP_POWERSHELL%" -NoProfile -Command "try { Get-CimInstance -ClassName MSPower_DeviceEnable -Namespace root/WMI -ErrorAction Stop | Set-CimInstance -Property @{Enable=$false} -ErrorAction Stop } catch { Get-WmiObject -Class MSPower_DeviceEnable -Namespace root/WMI -ErrorAction Stop | ForEach-Object { $_.Enable = $false; $_.Put() | Out-Null } }"
    if errorlevel 1 echo [WARNING] Windows could not update Device Manager power management.
    exit /b
)
if exist "%SystemRoot%\System32\wbem\wmic.exe" (
    "%SystemRoot%\System32\wbem\wmic.exe" /namespace:\\root\wmi path MSPower_DeviceEnable set Enable=FALSE
    if errorlevel 1 echo [WARNING] WMI could not update Device Manager power management.
    exit /b
)
if exist "%_SPP_POWERSHELL%" (
    "%_SPP_POWERSHELL%" -NoProfile -Command "$ErrorActionPreference = 'Stop'; Get-WmiObject -Class MSPower_DeviceEnable -Namespace root/WMI | ForEach-Object { $_.Enable = $false; $_.Put() | Out-Null }"
    if errorlevel 1 echo [WARNING] Windows could not update Device Manager power management.
    exit /b
)
echo [SKIP] Device power management requires Windows PowerShell or WMIC.
exit /b

:dptf
if %_maj% LSS 10 goto :skipDptf
if not defined _SPP_MODERN_PS goto :skipDptf
call :runEmbedded -Dptf
if errorlevel 1 echo [WARNING] Some targeted Intel DPTF devices could not be disabled.
exit /b

:skipDptf
echo [SKIP] Intel DPTF device control requires Windows 10 or later and Windows PowerShell 5.
exit /b

:telemetry
sc query DiagTrack >nul 2>&1
if errorlevel 1 (
    echo [SKIP] DiagTrack is not installed.
    exit /b
)
echo [*] Disabling telemetry (DiagTrack) service...
sc config DiagTrack start= disabled >nul
if errorlevel 1 echo [WARNING] Could not disable the DiagTrack service.
sc query DiagTrack | findstr /i /c:"STOPPED" >nul
if errorlevel 1 sc stop DiagTrack >nul
exit /b

:network
echo [*] Applying network optimizations...
reg add "HKLM\SOFTWARE\Policies\Microsoft\Windows\Psched" /v NonBestEffortLimit /t REG_DWORD /d 0 /f >nul
netsh int tcp show global >nul 2>&1
if errorlevel 1 (
    echo [SKIP] This Windows TCP stack has no global autotuning or offload controls.
    exit /b
)
netsh int tcp set global help 2>&1 | findstr /i /c:"chimney" >nul
if not errorlevel 1 (
    netsh int tcp set global chimney=enabled >nul
    if errorlevel 1 echo [WARNING] The TCP stack rejected Chimney Offload.
) else (
    echo [SKIP] TCP Chimney Offload is unavailable. Supported TCP tweaks continue.
)
netsh int tcp set global help 2>&1 | findstr /i /c:"autotuninglevel=" >nul
if not errorlevel 1 netsh int tcp set global autotuninglevel=normal >nul
netsh int tcp set global help 2>&1 | findstr /i /c:"rss=" >nul
if not errorlevel 1 netsh int tcp set global rss=enabled >nul
netsh int tcp set global help 2>&1 | findstr /i /c:"rsc=" >nul
if not errorlevel 1 netsh int tcp set global rsc=enabled >nul
netsh int tcp set global help 2>&1 | findstr /i /c:"ecncapability=" >nul
if not errorlevel 1 netsh int tcp set global ecncapability=enabled >nul
netsh int tcp show heuristics >nul 2>&1
if not errorlevel 1 netsh int tcp set heuristics disabled >nul
netsh int tcp set supplemental custom congestionprovider=ctcp >nul 2>&1
if errorlevel 1 (
    netsh int tcp set global congestionprovider=ctcp >nul 2>&1
    if errorlevel 1 echo [SKIP] This TCP stack does not accept the CTCP setting.
)
exit /b

:powerPlans
if %_maj% LSS 10 goto :skipPowerPlans
if not defined _SPP_MODERN_PS goto :skipPowerPlans
echo [*] Checking installed power plans...
call :runEmbedded
if errorlevel 1 echo [WARNING] Some power plan changes could not be completed. Review the messages above.
exit /b

:skipPowerPlans
echo [SKIP] The modern power plans require Windows 10 or later and Windows PowerShell 5.
exit /b

:boot
if %_maj% LSS 6 goto :skipBoot
if not exist "%SystemRoot%\System32\bcdedit.exe" goto :skipBoot
echo [*] Adjusting platform timers and AVX boot options...
bcdedit /enum ACTIVE | findstr /i /c:"useplatformclock" >nul
if not errorlevel 1 bcdedit /deletevalue useplatformclock >nul
if %_maj% GEQ 10 goto :applyDynamicTick
if %_min% GEQ 2 goto :applyDynamicTick
goto :applyXsave

:skipBoot
echo [SKIP] Boot Configuration Data is unavailable on this Windows version.
exit /b

:applyDynamicTick
bcdedit /set disabledynamictick yes >nul
if errorlevel 1 echo [WARNING] Could not set disabledynamictick.

:applyXsave
if %_maj% EQU 6 if %_min% LSS 1 exit /b
bcdedit /set xsavedisable 0 >nul
if errorlevel 1 echo [WARNING] Could not set xsavedisable.
exit /b

:platform
if %_maj% LSS 10 (
    echo [SKIP] The Modern Standby override and Windows 11 context-menu setting require newer Windows.
    exit /b
)
echo [*] Disabling Modern Standby and setting the classic context menu...
reg add "HKLM\System\CurrentControlSet\Control\Power" /v PlatformAoAcOverride /t REG_DWORD /d 0 /f >nul
reg add "HKCU\Software\Classes\CLSID\{86ca1aa0-34aa-4e8b-a509-50c905bae2a2}\InprocServer32" /f /ve >nul
exit /b

:registryPacks
if %_maj% LSS 10 goto :legacyRegistry
echo [*] Importing "Registry Tweaks to Make Windows Faster.reg"...
reg import "%~dp0Registry Tweaks to Make Windows Faster.reg"
if errorlevel 1 echo [WARNING] Windows reported an error importing the performance registry pack.
echo [*] Importing "TakeControl.reg"...
reg import "%~dp0TakeControl.reg"
if errorlevel 1 echo [WARNING] Windows reported an error importing TakeControl.reg.
echo [*] Applying registry-backed policies...
reg add "HKLM\SYSTEM\CurrentControlSet\Control\Power\PowerThrottling" /v "PowerThrottlingOff" /t REG_DWORD /d 1 /f >nul
if errorlevel 1 echo [WARNING] Could not apply PowerThrottlingOff - system path.
reg add "HKLM\SOFTWARE\Policies\Microsoft\Power\PowerThrottling" /v "PowerThrottlingOff" /t REG_DWORD /d 1 /f >nul
if errorlevel 1 echo [WARNING] Could not apply PowerThrottlingOff - Policies path.
reg add "HKLM\SOFTWARE\Policies\Microsoft\Windows\DeliveryOptimization" /v "DODownloadMode" /t REG_DWORD /d 0 /f >nul
if errorlevel 1 echo [WARNING] Could not apply DODownloadMode.
reg add "HKLM\SOFTWARE\Policies\Microsoft\Windows\Windows Search" /v "DisableWebSearch" /t REG_DWORD /d 1 /f >nul
if errorlevel 1 echo [WARNING] Could not apply DisableWebSearch.
reg add "HKLM\SOFTWARE\Policies\Microsoft\Windows\Windows Search" /v "ConnectedSearchUseWeb" /t REG_DWORD /d 0 /f >nul
if errorlevel 1 echo [WARNING] Could not apply ConnectedSearchUseWeb.
reg add "HKCU\SOFTWARE\Policies\Microsoft\Windows\Explorer" /v "DisableSearchBoxSuggestions" /t REG_DWORD /d 1 /f >nul
if errorlevel 1 echo [WARNING] Could not apply DisableSearchBoxSuggestions.
reg add "HKLM\SOFTWARE\Policies\Microsoft\Windows\CloudContent" /v "DisableSoftLanding" /t REG_DWORD /d 1 /f >nul
if errorlevel 1 echo [WARNING] Could not apply DisableSoftLanding.
reg add "HKLM\SOFTWARE\Policies\Microsoft\Windows\ScheduledDiagnostics" /v "Enabled" /t REG_DWORD /d 0 /f >nul
if errorlevel 1 echo [WARNING] Could not apply Scheduled Diagnostics Enabled.
reg add "HKLM\SOFTWARE\Policies\Microsoft\Windows\ScheduledDiagnostics" /v "EnabledExecution" /t REG_DWORD /d 0 /f >nul
if errorlevel 1 echo [WARNING] Could not apply EnabledExecution.
reg add "HKLM\SOFTWARE\Policies\Microsoft\Windows NT\CurrentVersion\Winlogon" /v "SyncForegroundPolicy" /t REG_DWORD /d 0 /f >nul
if errorlevel 1 echo [WARNING] Could not apply SyncForegroundPolicy.
reg add "HKLM\SOFTWARE\Policies\Microsoft\Windows\System" /v "DisableLogonBackgroundImage" /t REG_DWORD /d 1 /f >nul
if errorlevel 1 echo [WARNING] Could not apply DisableLogonBackgroundImage.
reg add "HKLM\SOFTWARE\Policies\Microsoft\Windows\System" /v "DisableAcrylicBackgroundOnLogon" /t REG_DWORD /d 1 /f >nul
if errorlevel 1 echo [WARNING] Could not apply DisableAcrylicBackgroundOnLogon.
exit /b

:legacyRegistry
echo [*] Applying desktop and service settings for older Windows...
reg add "HKCR\AllFilesystemObjects\shellex\ContextMenuHandlers\Copy To" /ve /d "{C2FBB630-2971-11D1-A18C-00C04FD75D13}" /f >nul
reg add "HKCR\AllFilesystemObjects\shellex\ContextMenuHandlers\Move To" /ve /d "{C2FBB631-2971-11D1-A18C-00C04FD75D13}" /f >nul
for %%i in ("AutoEndTasks=1" "HungAppTimeout=1000" "MenuShowDelay=5" "WaitToKillAppTimeout=1000" "LowLevelHooksTimeout=1") do (
    for /f "tokens=1,2 delims==" %%a in ("%%~i") do reg add "HKCU\Control Panel\Desktop" /v "%%a" /d "%%b" /f >nul
)
reg add "HKCU\Control Panel\Mouse" /v MouseHoverTime /d 6 /f >nul
for %%i in (NoLowDiskSpaceChecks LinkResolveIgnoreLinkInfo NoResolveSearch NoResolveTrack NoInternetOpenWith) do (
    reg add "HKCU\Software\Microsoft\Windows\CurrentVersion\Policies\Explorer" /v %%i /t REG_DWORD /d 1 /f >nul
)
reg add "HKLM\SYSTEM\CurrentControlSet\Control" /v WaitToKillServiceTimeout /d 2000 /f >nul
echo [SKIP] Windows 10 and 11 registry sections were skipped on this older release.
exit /b

:hmb
if %_maj% LSS 10 (
    echo [SKIP] This NVMe Host Memory Buffer tweak requires Windows 10 or later.
    exit /b
)
if not defined _SPP_MODERN_PS (
    echo [SKIP] The NVMe Host Memory Buffer script requires Windows PowerShell 5.
    exit /b
)
if exist "%~dp0Force HMB to use 64 MB.ps1" (
    echo [*] Applying "Force HMB to use 64 MB.ps1"...
    powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0Force HMB to use 64 MB.ps1"
    if errorlevel 1 echo [WARNING] The NVMe Host Memory Buffer script failed.
) else (
    echo [WARNING] "Force HMB to use 64 MB.ps1" not found.
)
exit /b

:trim
fsutil behavior query DisableDeleteNotify >nul 2>&1
if errorlevel 1 (
    echo [SKIP] This Windows version has no TRIM notification setting.
    exit /b
)
fsutil behavior set DisableDeleteNotify 0 >nul
if errorlevel 1 echo [WARNING] Could not enable TRIM notifications.
exit /b

:importOnly
if %_maj% LSS 10 goto :unsupportedImport
if not defined _SPP_MODERN_PS goto :unsupportedImport
call :runEmbedded
exit /b %errorlevel%

:unsupportedImport
echo The Ultra Performance import requires Windows 10 or later and Windows PowerShell 5.
exit /b 1

:runEmbedded
set "_SPP_TASK=%~1"
"%_SPP_POWERSHELL%" -NoProfile -Command "$ErrorActionPreference = 'Stop'; try { $parts = [IO.File]::ReadAllText($env:_SPP_BATCH) -split '(?m)^:SPP_POWER_PLAN_SCRIPT\r?$', 2; if ($parts.Count -ne 2) { throw 'Embedded script marker not found.' }; & ([scriptblock]::Create($parts[1])) -ImportOnly:([bool]$env:_SPP_IMPORT_ONLY) -Dptf:($env:_SPP_TASK -eq '-Dptf') } catch { [Console]::Error.WriteLine($_.Exception.Message); exit 1 }"
exit /b %errorlevel%

:SPP_POWER_PLAN_SCRIPT
# PowerShell payload. CMD exits before reaching this section.
param([switch]$ImportOnly, [switch]$Dptf)

$ErrorActionPreference = 'Stop'
function Disable-TargetedDptfDevices {
    $deviceIds = @(
        '*INT3400',
        '*INT3402',
        '*INT3403',
        '*INT3404',
        '*INT3407',
        '*INT3409',
        '*INTC1040',
        '*INTC1041',
        '*INTC1043',
        '*INTC1044',
        '*INTC1045',
        '*INTC1046',
        '*INTC10A0',
        '*INTC10A1',
        'PCI\VEN_8086&DEV_1603&CC_1180',
        'PCI\VEN_8086&DEV_1903&CC_1180',
        'PCI\VEN_8086&DEV_461D&CC_1180',
        'PCI\VEN_8086&DEV_8A03&CC_1180',
        'PCI\VEN_8086&DEV_9A03&CC_1180',
        'PCI\VEN_8086&DEV_9C24&CC_1180',
        'PCI\VEN_8086&DEV_A131&CC_1180',
        'PCI\VEN_8086&DEV_A71D&CC_1180'
    )
    $devices = Get-CimInstance -ClassName Win32_PnPEntity -Filter 'Present = TRUE' -Property PNPDeviceID, HardwareID, CompatibleID, ConfigManagerErrorCode
    $targetDevices = @(foreach ($device in $devices) {
        $ids = @($device.HardwareID) + @($device.CompatibleID)
        foreach ($pattern in $deviceIds) {
            if ($ids -like $pattern) {
                $device
                break
            }
        }
    })
    if ($targetDevices.Count -eq 0) {
        Write-Host '[SKIP] No targeted Intel DPTF devices are present.'
        return
    }

    $disableCmdlet = Get-Command Disable-PnpDevice -ErrorAction SilentlyContinue
    $pnp = Join-Path $env:SystemRoot 'System32\pnputil.exe'
    $hasPnpDisable = (Test-Path -LiteralPath $pnp) -and ((& $pnp '/?' | Out-String) -match '/disable-device')
    if (!$hasPnpDisable -and !$disableCmdlet) {
        Write-Host '[SKIP] This Windows version has no supported way to disable the matched devices.'
        return
    }
    foreach ($device in $targetDevices) {
        $instance = $device.PNPDeviceID
        if ($device.ConfigManagerErrorCode -eq 22) {
            Write-Host "[SKIP] Already disabled: $instance"
            continue
        }
        if ($hasPnpDisable) {
            & $pnp '/disable-device' $instance
            if ($LASTEXITCODE -eq 0) { continue }
        }
        if ($disableCmdlet) {
            Disable-PnpDevice -InstanceId $instance -Confirm:$false -ErrorAction Stop
        } else {
            throw "Could not disable the target device $instance."
        }
    }
}

if ($Dptf) {
    Disable-TargetedDptfDevices
    return
}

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

function Restore-BuiltInPowerPlan([guid]$Guid) {
    if (@(Get-InstalledPlans).Guid -contains "$Guid") {
        throw 'The built-in plan appeared during import and was preserved.'
    }
    if (!('SSP.NativePowerPlan' -as [type])) {
        Add-Type -TypeDefinition @'
using System;
using System.Runtime.InteropServices;
namespace SSP {
    public static class NativePowerPlan {
        [DllImport("powrprof.dll")]
        public static extern uint PowerRestoreIndividualDefaultPowerScheme(ref Guid schemeGuid);
    }
}
'@
    }
    $result = [SSP.NativePowerPlan]::PowerRestoreIndividualDefaultPowerScheme([ref]$Guid)
    if ($result -ne 0) {
        throw "Windows could not restore its built-in power plan $Guid (Win32 status $result)."
    }
}

function Install-PerformancePlan {
    param([string]$Name, [string]$File, [string]$SourceGuid)

    $installed = @(Get-InstalledPlans)
    $existing = @($installed | Where-Object {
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
    $restoreBuiltIn = $SourceGuid -and $installed.Guid -notcontains $SourceGuid
    if ($restoreBuiltIn) {
        $template = "HKLM:\SYSTEM\CurrentControlSet\Control\Power\User\Default\PowerSchemes\$SourceGuid"
        if (!(Test-Path -LiteralPath $template -PathType Container)) {
            Write-Host "[SKIP] This Windows installation has no $Name template."
            return $existing.Guid
        }
    }

    $previous = Get-ActivePlanGuid
    $newGuid = [guid]::NewGuid().ToString()
    $createdPresets = [Collections.Generic.List[string]]::new()
    try {
        if ($Name -eq 'Ultra Performance') {
            Import-VerifiedUltraPlan -File $File -PlanGuid $newGuid -CreatedPresets $createdPresets | Out-Null
        } elseif ($SourceGuid) {
            if ($restoreBuiltIn) {
                Restore-BuiltInPowerPlan -Guid $SourceGuid
                $newGuid = $SourceGuid
            } else {
                Invoke-PowerCfg -Arguments @('/duplicatescheme', $SourceGuid, $newGuid) | Out-Null
            }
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
    $ultimate = @()
    $installUltimate = Read-Host 'Install the Windows built-in Ultimate Performance plan? (Y/N, default N)'
    if ($installUltimate -match '^\s*(y|yes)\s*$') {
        $ultimate = @(Install-PerformancePlan -Name 'Ultimate Performance' -SourceGuid $ultimateGuid)
    } else {
        Write-Host '[SKIP] Windows Ultimate Performance was not requested.'
    }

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
