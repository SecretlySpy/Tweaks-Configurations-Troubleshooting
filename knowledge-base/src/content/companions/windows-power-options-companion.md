---
title: Chapter map, Windows 10 vs. 11 comparison, and restored Power Slider figures
description: Maps the 1,195-page OEM customization PDF to its actual Windows power sections, adds a Windows 11 Power mode comparison, and restores the two Power Slider screenshots.
guide: windows-power-options
sources:
  - Setups/OS Environment/Windows/Troubleshooting and Tweak Guides for Windows/Power Option Guides.pdf
keywords: [Power Option Guides, powercfg, power slider, power throttling, processor power management, core parking, CPMINCORES, PERFBOOSTMODE, Modern Standby, Windows 10, Windows 11]
platforms: [windows]
category: tweaks
---

<ol class="visual-path">
  <li><strong>Pick your OS UI</strong><span>Compare Windows 10’s taskbar slider against Windows 11’s <strong>Settings → Power &amp; battery</strong> dropdown below.</span></li>
  <li><strong>Jump to PDF pages</strong><span>Use page 92 for the Power Slider and pages 1080–1173 for individual power subgroups.</span></li>
  <li><strong>Verify device support</strong><span>Confirm a setting exists on your active Balanced/overlay scheme before editing hidden power GUIDs.</span></li>
</ol>

<p class="checkpoint"><strong>Check</strong> Missing Power mode selector → check whether a non-Balanced custom power plan or organization policy is active before touching registry settings.</p>

## Windows 10 vs. Windows 11 Power mode comparison

<div class="ui-frame">
  <div class="ui-frame-bar">
    <span>Where to switch power modes on Windows 10 vs. Windows 11</span>
    <span class="ui-frame-badge">UI comparison</span>
  </div>
  <div class="compare-grid">
    <div class="compare-card">
      <span class="status-tag">Windows 10 (Historical PDF UI)</span>
      <h4>Taskbar battery icon → Slider flyout</h4>
      <p><strong>Location:</strong> Click the taskbar battery icon (shown in the restored p. 92 capture below).</p>
      <p><strong>Modes:</strong> <em>Battery saver</em> · <em>Better battery</em> · <em>Better performance</em> · <em>Best performance</em>.</p>
      <p><strong>Per-app throttling:</strong> <em>Settings → System → Battery → Battery usage by app</em> (p. 97).</p>
    </div>
    <div class="compare-card">
      <span class="status-tag">Windows 11 (Current)</span>
      <h4>Settings → System → Power &amp; battery → Power mode</h4>
      <p><strong>Location:</strong> Separate dropdowns for <strong>Plugged in</strong> and <strong>On battery</strong> inside Settings (no taskbar slider flyout).</p>
      <p><strong>Modes:</strong> <em>Best power efficiency</em> · <em>Balanced</em> · <em>Best performance</em>.</p>
      <p><strong>Under the hood:</strong> Underlying <code>powercfg</code> overlay schemes, PPM GUIDs, and Modern Standby policies remain supported.</p>
    </div>
  </div>
</div>

## Where the power settings actually live in the 1,195-page PDF

`Power Option Guides.pdf` is a compiled Microsoft Windows 10 OEM customization manual covering Desktop, Mobile, and Power settings. Because the web transcript flattens the PDF’s 1,488 internal bookmark links, use this verified index to jump straight to the right pages:

| PDF pages | Chapter / section | Scope & status |
| --- | --- | --- |
| **p. 1–14** | Cover & Table of Contents | Full document directory |
| **p. 17–91** | Desktop OEM customizations (Start layout XML, OOBE, Retail Demo) | Windows 10 OEM provisioning reference |
| **p. 92–98** | **Windows performance power slider & Power throttling** | Four power slider modes, overlay GUIDs, `powercfg` queries, and app power throttling |
| **p. 99–379** | Dark mode, Get Help, Pen & Touch, Startup logo, Windows SIM | General desktop OEM deployment |
| **p. 380–1079** | Mobile customizations (MCSF / Windows 10 Mobile) | **Legacy / discontinued platform.** Original Microsoft MCSF URLs now return HTTP 404. |
| **p. 1080–1173** | **Power settings (core reference)** | Detailed subgroup reference indexed below |
| **p. 1174–1195** | Preinstalled apps & document change history | OEM app catalog and revision log |

### Core Power Settings index (pages 1080–1173)

| PDF pages | Power subgroup | Notable settings documented |
| --- | --- | --- |
| **p. 1083–1087** | Adaptive hibernate | `StandbyBudgetPercent`, `StandbyReserveTime` |
| **p. 1088–1091** | Power controls | `EnableInputSuppression`, `IgnoreCsComplianceCheck`, `LidNotificationsAreReliable` |
| **p. 1092–1105** | Processor power management — Core parking | `CPMinCores`, `CPMaxCores`, `CPIncreaseTime`, `CPDecreaseTime`, `CPConcurrency`, `CPDistribution`, `CPHeadroom`, `CpLatencyHintUnpark` |
| **p. 1106–1118** | Processor power management — Performance state engine | `MaxPerformance`, `MinPerformance`, `PerfIncreaseThreshold`, `PerfDecreaseThreshold`, `PerfAutonomousMode`, `PerfEnergyPreference`, `DutyCycling` |
| **p. 1119–1125** | Processor power management — Heterogeneous scheduling | `HeteroIncreaseThreshold`, `HeteroDecreaseThreshold`, `HeteroClass1InitialPerf`, `HeteroClass0FloorPerf` |
| **p. 1126–1132** | Battery settings | Critical/low battery actions, thresholds, warnings, reserve battery level |
| **p. 1133–1138** | Power button and lid settings | Lid open/close actions, power/sleep button actions, forced shutdown |
| **p. 1139–1145** | Display settings | Adaptive display idle timeout, dim timeout, brightness levels |
| **p. 1146–1150** | Disk settings | Burst ignore time, disk idle timeout, AHCI Link Power Management (`HIPM/DIPM`) |
| **p. 1151–1155** | Energy Saver & PCI Express | Battery threshold, brightness, PCIe Link State Power Management (`ASPM`) |
| **p. 1156–1170** | Sleep & other power settings | Away mode, hybrid sleep, wake timers, hibernate/sleep timeouts, resume password, standby networking |
| **p. 1171–1173** | Legacy configuration options | `PERFBOOSTMODE`, `PERFBOOSTPOL` |

## Restored source figures (Windows 10 Performance Power Slider)

The PDF contains 81 raster placements across 52 pages (most in OOBE, Retail Demo, and legacy Mobile chapters). The two power-management captures from pages 92 and 97 are restored directly from the PDF below:

<figure>
  <img src="/Tweaks-Configurations-Troubleshooting/assets/companions/windows-power-options/power-slider-flyout-p92.png" alt="Windows 10 taskbar battery flyout showing the Performance Power Slider set to Better performance between Best battery life and Best performance" width="361" height="469" loading="lazy" decoding="async" />
  <figcaption>Source PDF page 92 (Windows 10): Taskbar battery flyout displaying the Performance Power Slider set to <em>Better performance</em>.</figcaption>
</figure>

<figure>
  <img src="/Tweaks-Configurations-Troubleshooting/assets/companions/windows-power-options/power-throttling-app-p97.png" alt="Windows 10 Settings Battery usage by app screen showing background power throttling checkboxes for an application" width="429" height="469" loading="lazy" decoding="async" />
  <figcaption>Source PDF page 97 (Windows 10): Per-app background power throttling controls under <em>Battery usage by app</em>.</figcaption>
</figure>

## Official references

- [Change the power mode for your Windows PC (Windows 11 &amp; 10 — Microsoft Support)](https://support.microsoft.com/en-us/windows/experience/change-the-power-mode-for-your-windows-pc)
- [Customize the Windows performance power slider (Microsoft Learn)](https://learn.microsoft.com/en-us/windows-hardware/customize/desktop/customize-power-slider)
- [Configure processor power management (PPM) options (Microsoft Learn)](https://learn.microsoft.com/en-us/windows-hardware/customize/power-settings/configure-processor-power-management-options)
- [PowerCfg command-line options (Microsoft Learn)](https://learn.microsoft.com/en-us/windows-hardware/design/device-experiences/powercfg-command-line-options)
- [Windows Modern Standby overview (Microsoft Learn)](https://learn.microsoft.com/en-us/windows-hardware/design/device-experiences/modern-standby)
