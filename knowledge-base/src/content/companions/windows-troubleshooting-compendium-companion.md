---
title: Restored source hyperlinks, syntax clarifications, and safer alternatives
description: Restores all 10 source links omitted from the plain transcript, flags legacy or risky procedures, and pairs them with official Microsoft documentation.
guide: windows-troubleshooting-compendium
sources:
  - Setups/OS Environment/Windows/Troubleshooting and Tweak Guides for Windows/Troubleshooting and Tweak Guides for Windows.docx
  - Setups/OS Environment/Windows/Troubleshooting and Tweak Guides for Windows/Troubleshooting and Tweak Guides for Windows.pdf
keywords: [DISM, SFC, HPET, bcdedit, Hyper-V, ReadyBoost, Visual C++, DLL, WSA, KB5015684, GeForce 14109, Chrome extensions]
platforms: [windows]
category: troubleshooting
---

## Restored source hyperlinks

The `.docx` and `.pdf` originals contain 10 inline hyperlinks, while the combined web transcript surfaced only three raw URLs. The original links are listed below alongside current status and safer official alternatives:

| Topic in original | Source-authored reference | Clarification & official alternative |
| --- | --- | --- |
| ReadyBoost (Windows 7/8) | HatsOffSecurity ReadyBoost guide · YouTube ReadyBoost Methods 2 & 3 | **Legacy procedure.** Modern Windows 10/11 SSD systems do not benefit from ReadyBoost. |
| Missing `msvcp140_codecvt_ids.dll` / `mfc140u.dll` | `dll-files.com` individual DLL pages · TechPowerUp Visual C++ All-in-One | **Safety recommendation:** avoid downloading standalone `.dll` files from third-party sites. Install the official [Microsoft Visual C++ Redistributable](https://learn.microsoft.com/en-us/cpp/windows/latest-supported-vc-redist) instead (x64 and x86 if 32-bit apps need it). |
| GeForce Experience Error `14109` (NV Telemetry) | Reddit `r/GeForceExperience` fix thread · NVIDIA GeForce Forums thread | Community threads for legacy GeForce Experience; NVIDIA App replaces GeForce Experience on newer driver releases. |
| Enable / disable Hyper-V on Windows 11 | PromptResolve Hyper-V methods | See exact DISM syntax verification below and [Microsoft’s Hyper-V installation guide](https://learn.microsoft.com/en-us/virtualization/hyper-v-on-windows/quick-start/enable-hyper-v). |
| Google Play Store on Windows 11 | YouTube WSA tutorial | **Legacy / discontinued.** Microsoft ended support for Windows Subsystem for Android (WSA) on March 5, 2025. |
| Prevent Chrome extension uninstallation | TheWindowsClub Chrome extension guide | See the repository’s [Require an extension on managed Chrome](/Tweaks-Configurations-Troubleshooting/reference/chrome-extension-policy/) reference for Chrome’s documented `ExtensionInstallForcelist` policy. |
| Windows 10 IoT LTSC 21H2 → 22H2 (`KB5015684`) | Direct `.msu` link in source | Verify package hashes against the [Microsoft Update Catalog search for KB5015684](https://www.catalog.update.microsoft.com/Search.aspx?q=KB5015684). |

## Command syntax & recovery clarifications

- **DISM Hyper-V commands:** In Command Prompt (`DISM`), switches use forward slashes (`/`). Use:
  ```cmd
  DISM /Online /Enable-Feature /All /FeatureName:Microsoft-Hyper-V
  DISM /Online /Disable-Feature /FeatureName:Microsoft-Hyper-V-All
  ```
  The source table’s enable row mixes `-All` (a PowerShell `Enable-WindowsOptionalFeature` parameter) into a `DISM` command; `/All` is the valid `DISM` switch.
- **HPET rollback conflict:** The original notes suggest `bcdedit /set useplatformclock true` to "re-enable" default timing. On modern Windows 10/11 systems, `useplatformclock` is **not set** by default—forcing it to `true` locks Windows to the slower HPET timer. To return to Windows defaults, delete both overrides and reboot:
  ```cmd
  bcdedit /deletevalue useplatformclock
  bcdedit /deletevalue disabledynamictick
  ```
- **Disabling C-States (`intelppm.sys`):** Renaming `intelppm.sys` or setting its `Start` value to `4` disables Intel processor power management completely, preventing turbo/frequency scaling and increasing heat and power draw. Keep a System Restore point or Windows Recovery Environment access ready before testing.
- **System image repair order:** When repairing corrupted OS files, run `DISM /Online /Cleanup-Image /RestoreHealth` first so the component store is healthy, then run `sfc /scannow`.

## Official references

- [Latest supported Visual C++ Redistributable downloads (Microsoft Learn)](https://learn.microsoft.com/en-us/cpp/windows/latest-supported-vc-redist)
- [Repair a Windows image with DISM (Microsoft Learn)](https://learn.microsoft.com/en-us/windows-hardware/manufacture/desktop/repair-a-windows-image)
- [System File Checker (`sfc`) reference (Microsoft Learn)](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/sfc)
- [BCDEdit `/set` options (Microsoft Learn)](https://learn.microsoft.com/en-us/windows-hardware/drivers/devtest/bcdedit--set)
- [Install Hyper-V on Windows (Microsoft Learn)](https://learn.microsoft.com/en-us/virtualization/hyper-v-on-windows/quick-start/enable-hyper-v)
- [PowerCfg command-line options (Microsoft Learn)](https://learn.microsoft.com/en-us/windows-hardware/design/device-experiences/powercfg-command-line-options)
