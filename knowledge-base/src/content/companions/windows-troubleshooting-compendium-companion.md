---
title: Windows servicing, recovery commands, and source references
description: Check which Windows update path applies, use current recovery references, and locate the ten original Word and PDF links.
guide: windows-troubleshooting-compendium
sources:
  - Setups/OS Environment/Windows/Troubleshooting and Tweak Guides for Windows/Troubleshooting and Tweak Guides for Windows.docx
  - Setups/OS Environment/Windows/Troubleshooting and Tweak Guides for Windows/Troubleshooting and Tweak Guides for Windows.pdf
keywords: [DISM, SFC, HPET, bcdedit, Hyper-V, ReadyBoost, Visual C++, DLL, WSA, KB5015684, GeForce 14109, Chrome extensions]
platforms: [windows]
category: troubleshooting
---

<ol class="visual-path"><li>Identify edition</li><li>Check channel</li><li>Choose recovery</li></ol>


### Check your Windows edition before using KB5015684

Open **Settings → System → About → Windows specifications**. Read **Edition**, **Version**, and **OS build** together.

<dl class="companion-choices">
  <div>
    <dt>Windows 10 IoT Enterprise LTSC 2021</dt>
    <dd>Version <strong>21H2</strong>, build <strong>19044</strong>. Use the quality and security updates for the LTSC 2021 release. Microsoft lists those updates under <a href="https://learn.microsoft.com/en-us/windows/iot/iot-enterprise/whats-new/release-history#windows-iot-enterprise-ltsc-releases">IoT Enterprise LTSC releases</a>.</dd>
  </div>
  <div>
    <dt>Windows 10 IoT Enterprise · General Availability Channel</dt>
    <dd>Microsoft lists <strong>22H2</strong>, build <strong>19045</strong>, in this channel. <a href="https://support.microsoft.com/en-us/servicing/os/windows-10/2022/06/kb5015684-featured-update-to-windows-10-version-22h2-by-using-an-enablement-package">KB5015684</a> was the enablement package for eligible releases in this channel. Microsoft distributed it through Windows Update and WSUS.</dd>
  </div>
</dl>

<div class="notice notice--warning companion-callout">
  <p><strong>Keep LTSC 2021 on its LTSC servicing path.</strong> Treat the original standalone package reference as historical. Microsoft lists the Update Catalog as unavailable for KB5015684. For a move to a newer LTSC release, follow the deployment guidance for that release.</p>
</div>

### Command syntax and recovery

- **Hyper-V.** The Command Prompt version of DISM uses `/All`. Check edition and hardware requirements in [Microsoft’s Hyper-V installation guide](https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/get-started/install-hyper-v) before changing the feature.
  ```cmd
  DISM /Online /Enable-Feature /All /FeatureName:Microsoft-Hyper-V
  DISM /Online /Disable-Feature /FeatureName:Microsoft-Hyper-V-All
  ```
- **Timer rollback.** Microsoft documents `useplatformclock` and `disabledynamictick` as debugging settings. If you added an override to a boot entry that previously used Windows defaults, remove the value you added and restart. For a previously configured value, restore the recorded setting instead.
  ```cmd
  bcdedit /deletevalue useplatformclock
  bcdedit /deletevalue disabledynamictick
  ```
- **Processor power management.** Use Windows power settings and the device manufacturer’s guidance before changing a system driver or its service configuration. [Microsoft processor power management options](https://learn.microsoft.com/en-us/windows-hardware/customize/power-settings/configure-processor-power-management-options)
- **System image repair.** Run `DISM /Online /Cleanup-Image /RestoreHealth` before `sfc /scannow` so the component store is ready for System File Checker.

### Original hyperlink inventory

The Word and PDF versions contain the same ten hyperlinks. Use the PDF page numbers to locate the exact originals. The current guidance column identifies usable references and replacements.

| PDF page | Original reference | Current guidance |
| --- | --- | --- |
| 7 | [Hats Off Security · Force Enabling ReadyBoost](https://hatsoffsecurity.com/2015/05/31/force-enabling-readyboost-windows-78/comment-page-1/) | Historical Windows 7/8 procedure. |
| 7 | ReadyBoost methods 2 and 3 · YouTube | The video could not be verified. See the first ReadyBoost entry for the source context. |
| 9 | `msvcp140_codecvt_ids.dll` · DLL-Files.com | Use Microsoft’s [Visual C++ Redistributable](https://learn.microsoft.com/en-us/cpp/windows/latest-supported-vc-redist) for the app’s architecture. |
| 9 | `mfc140u.dll` · DLL-Files.com | Use the Microsoft redistributable for the affected app. |
| 9 | Visual C++ Redistributable All-in-One · TechPowerUp | Third-party bundle. Use official Microsoft installers for the runtimes the app requires. |
| 12 | GeForce Experience Error `14109` · Reddit | The old workaround changes broad folder permissions. Check [NVIDIA’s current app guidance](https://www.nvidia.com/en-us/geforce/news/nvidia-app-download-and-features/) for supported hardware. |
| 12 | GeForce Experience Error `14109` · NVIDIA forums | Legacy forum thread. Use [NVIDIA’s support resources](https://www.nvidia.com/en-us/support/) for a current driver or app issue. |
| 12 | Enable or disable Hyper-V · PromptResolve | The original destination redirects to unrelated content. Use [Microsoft’s Hyper-V installation guide](https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/get-started/install-hyper-v). |
| 13 | Google Play Store on Windows 11 · YouTube | Legacy Windows Subsystem for Android procedure. [Microsoft’s availability notice](https://support.microsoft.com/en-us/windows/apps/mobileapps/apps-from-the-amazon-appstore) records its removal in March 2025. |
| 13 | [Chrome extension removal policy · TheWindowsClub](https://www.thewindowsclub.com/prevent-uninstallation-of-chrome-extensions) | Use [Require an extension on managed Chrome](/Tweaks-Configurations-Troubleshooting/reference/chrome-extension-policy/) for Google’s current policy references. |

### Official recovery references

- [Repair a Windows image with DISM (Microsoft Learn)](https://learn.microsoft.com/en-us/windows-hardware/manufacture/desktop/repair-a-windows-image)
- [System File Checker (`sfc`) reference (Microsoft Learn)](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/sfc)
- [BCDEdit `/set` options (Microsoft Learn)](https://learn.microsoft.com/en-us/windows-hardware/drivers/devtest/bcdedit--set)
- [PowerCfg command-line options (Microsoft Learn)](https://learn.microsoft.com/en-us/windows-hardware/design/device-experiences/powercfg-command-line-options)
