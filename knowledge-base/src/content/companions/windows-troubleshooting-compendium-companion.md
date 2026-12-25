---
title: Windows servicing, recovery commands, and source references
description: Puts Windows edition servicing decisions ahead of historical package text, splits opposing Hyper-V and timer rollback commands into separate copy blocks, and maps all ten original hyperlinks.
guide: windows-troubleshooting-compendium
sources:
  - Setups/OS Environment/Windows/Troubleshooting and Tweak Guides for Windows/Troubleshooting and Tweak Guides for Windows.docx
  - Setups/OS Environment/Windows/Troubleshooting and Tweak Guides for Windows/Troubleshooting and Tweak Guides for Windows.pdf
keywords: [DISM, SFC, HPET, bcdedit, Hyper-V, ReadyBoost, Visual C++, DLL, WSA, KB5015684, GeForce 14109, Chrome extensions]
platforms: [windows]
category: troubleshooting
---

<ol class="visual-path">
  <li><strong>Check edition &amp; build</strong><span>Read <strong>Edition</strong>, <strong>Version</strong>, and <strong>OS build</strong> together under <em>Settings → System → About</em> before picking any update package.</span></li>
  <li><strong>Pick one exact block</strong><span>Use only the matching Hyper-V or timer rollback command below—never copy opposing enable/disable blocks together.</span></li>
  <li><strong>Repair in order</strong><span>For system corruption, repair the Windows image with DISM before running System File Checker (<code>sfc /scannow</code>).</span></li>
</ol>

<p class="checkpoint"><strong>Check</strong> If a package does not match your edition’s servicing channel (LTSC vs. General Availability), stop and follow Microsoft’s release history for your exact edition.</p>

### Servicing decision: check your Windows edition before using KB5015684

Open **Settings → System → About → Windows specifications** and compare **Edition**, **Version**, and **OS build** together before reading the historical package text below:

<dl class="companion-choices">
  <div>
    <dt>Windows 10 IoT Enterprise LTSC 2021</dt>
    <dd>Version <strong>21H2</strong>, build <strong>19044</strong>. Stay on LTSC 2021 quality and security updates listed under <a href="https://learn.microsoft.com/en-us/windows/iot/iot-enterprise/whats-new/release-history#windows-iot-enterprise-ltsc-releases">IoT Enterprise LTSC releases</a>.</dd>
  </div>
  <div>
    <dt>Windows 10 IoT Enterprise · General Availability Channel</dt>
    <dd>Microsoft lists <strong>22H2</strong>, build <strong>19045</strong>, in this channel. <a href="https://support.microsoft.com/en-us/servicing/os/windows-10/2022/06/kb5015684-featured-update-to-windows-10-version-22h2-by-using-an-enablement-package">KB5015684</a> was the enablement package for eligible releases in this channel via Windows Update and WSUS.</dd>
  </div>
</dl>

<div class="notice notice--warning companion-callout">
  <p><strong>Keep LTSC 2021 on its LTSC servicing path.</strong> Treat the standalone package URL in the archived guide as historical—Microsoft lists the Update Catalog as unavailable for KB5015684. Moving to a newer LTSC version requires following that release’s deployment workflow.</p>
</div>

### Hyper-V feature toggles (separate copy blocks)

Verify edition and virtualization prerequisites in [Microsoft’s Hyper-V installation guide](https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/get-started/install-hyper-v) before toggling Hyper-V. The Command Prompt form of DISM uses `/All`:

<div class="compare-grid">
  <div class="compare-card">
    <span class="status-tag">Enable Hyper-V</span>
    <h4>Install Hyper-V feature</h4>
    <p>Run in an elevated Command Prompt when enabling virtualization:</p>
    <pre>DISM /Online /Enable-Feature /All /FeatureName:Microsoft-Hyper-V</pre>
  </div>
  <div class="compare-card">
    <span class="status-tag">Disable Hyper-V</span>
    <h4>Remove Hyper-V only when intended</h4>
    <p>Run in an elevated Command Prompt only if you intend to uninstall Hyper-V:</p>
    <pre>DISM /Online /Disable-Feature /FeatureName:Microsoft-Hyper-V-All</pre>
  </div>
</div>

### Boot timer rollback (separated by override)

Microsoft documents `useplatformclock` and `disabledynamictick` as debugging overrides. If you previously added one override to a default Windows boot entry, delete only the exact value you added and restart (if a prior custom value existed, restore that recorded value instead):

<div class="compare-grid">
  <div class="compare-card">
    <span class="status-tag">Override 1 · Platform clock</span>
    <h4>Remove <code>useplatformclock</code> only</h4>
    <pre>bcdedit /deletevalue useplatformclock</pre>
  </div>
  <div class="compare-card">
    <span class="status-tag">Override 2 · Dynamic tick</span>
    <h4>Remove <code>disabledynamictick</code> only</h4>
    <pre>bcdedit /deletevalue disabledynamictick</pre>
  </div>
</div>

### System image repair sequence &amp; power note

Run DISM first so the local component store is healthy before System File Checker verifies protected files:

<ol class="trace-chain">
  <li><strong>1. Repair component store</strong><code>DISM /Online /Cleanup-Image /RestoreHealth</code></li>
  <li><strong>2. Verify &amp; repair system files</strong><code>sfc /scannow</code></li>
  <li><strong>3. Processor power note</strong>Prefer Windows power settings and OEM drivers over disabling system processor services (<a href="https://learn.microsoft.com/en-us/windows-hardware/customize/power-settings/configure-processor-power-management-options">Microsoft PPM docs</a>).</li>
</ol>

### Original hyperlink inventory

The Word and PDF versions contain the same ten hyperlinks. Use the PDF page numbers to locate each original reference alongside current verified replacements:

| PDF page | Original reference | Current guidance |
| --- | --- | --- |
| 7 | Hats Off Security · Force Enabling ReadyBoost (2015) | Historical Windows 7/8 procedure (archived blog post). |
| 7 | ReadyBoost methods 2 and 3 · YouTube | Video could not be verified. See the first ReadyBoost entry for source context. |
| 9 | `msvcp140_codecvt_ids.dll` · DLL-Files.com | Use Microsoft’s [Visual C++ Redistributable](https://learn.microsoft.com/en-us/cpp/windows/latest-supported-vc-redist) matching the app’s architecture. |
| 9 | `mfc140u.dll` · DLL-Files.com | Use the official Microsoft redistributable for the affected app. |
| 9 | Visual C++ Redistributable All-in-One · TechPowerUp | Third-party bundle. Prefer official Microsoft installers for required runtimes. |
| 12 | GeForce Experience Error `14109` · Reddit | Old workaround changes broad folder permissions. Check [NVIDIA’s current app guidance](https://www.nvidia.com/en-us/geforce/news/nvidia-app-download-and-features/) for supported hardware. |
| 12 | GeForce Experience Error `14109` · NVIDIA forums | Legacy forum thread. Use [NVIDIA’s support resources](https://www.nvidia.com/en-us/support/) for current driver or app issues. |
| 12 | Enable or disable Hyper-V · PromptResolve | Original destination redirects to unrelated content. Use [Microsoft’s Hyper-V installation guide](https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/get-started/install-hyper-v). |
| 13 | Google Play Store on Windows 11 · YouTube | Legacy Windows Subsystem for Android guide. [Microsoft’s availability notice](https://support.microsoft.com/en-us/windows/apps/mobileapps/apps-from-the-amazon-appstore) records its removal in March 2025. |
| 13 | Chrome extension removal policy · TheWindowsClub | Archived blog post. Use [Require an extension on managed Chrome](/Tweaks-Configurations-Troubleshooting/reference/chrome-extension-policy/) for Google’s current enterprise policy references. |

### Official recovery references

- [Repair a Windows image with DISM (Microsoft Learn)](https://learn.microsoft.com/en-us/windows-hardware/manufacture/desktop/repair-a-windows-image)
- [System File Checker (`sfc`) reference (Microsoft Learn)](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/sfc)
- [BCDEdit `/set` options (Microsoft Learn)](https://learn.microsoft.com/en-us/windows-hardware/drivers/devtest/bcdedit--set)
- [PowerCfg command-line options (Microsoft Learn)](https://learn.microsoft.com/en-us/windows-hardware/design/device-experiences/powercfg-command-line-options)
