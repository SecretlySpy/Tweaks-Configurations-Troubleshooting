---
title: Chapter map, restored Power Slider figures, and current power docs
description: Maps the 1,195-page OEM customization PDF to its actual Windows power sections, restores the Power Slider screenshots, and flags legacy Windows 10 Mobile chapters.
guide: windows-power-options
sources:
  - Setups/OS Environment/Windows/Troubleshooting and Tweak Guides for Windows/Power Option Guides.pdf
keywords: [Power Option Guides, powercfg, power slider, power throttling, processor power management, core parking, CPMINCORES, PERFBOOSTMODE, Modern Standby, Windows 10, Windows 11]
platforms: [windows]
category: tweaks
---

<ol class="visual-path"><li>Find chapter</li><li>Compare modes</li><li>Check support</li></ol>


## Where the power settings actually live in the 1,195-page PDF

`Power Option Guides.pdf` is a compiled Microsoft Windows 10 OEM customization manual covering Desktop, Mobile, and Power settings. Because the web transcript flattens the PDF’s internal bookmarks (1,488 internal link annotations), use this verified page index to jump directly to the relevant sections in the transcript or original PDF:

| PDF pages | Chapter / section | Scope & status |
| --- | --- | --- |
| **p. 1–14** | Cover & Table of Contents | Full document directory |
| **p. 17–91** | Desktop OEM customizations (Start layout XML, OOBE, Retail Demo) | Windows 10 OEM provisioning reference |
| **p. 92–98** | **Windows performance power slider & Power throttling** | Directly covers the four power slider modes, overlay GUIDs, `powercfg` queries, and app power throttling |
| **p. 99–379** | Dark mode, Get Help, Pen & Touch, Startup logo, Windows SIM | General desktop OEM deployment |
| **p. 380–1079** | Mobile customizations (MCSF / Windows 10 Mobile) | **Legacy / discontinued platform.** Original Microsoft MCSF customization URLs now return HTTP 404. |
| **p. 1080–1173** | **Power settings (core reference)** | Detailed subgroup reference listed below |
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

## Restored source figures (Windows Performance Power Slider)

The PDF contains 81 raster placements across 52 pages (most in OOBE, Retail Demo, and legacy Mobile chapters). The two power-management figures from pages 92 and 97 are restored directly from the PDF below:

<figure>
  <img src="/Tweaks-Configurations-Troubleshooting/assets/companions/windows-power-options/power-slider-flyout-p92.png" alt="Windows 10 taskbar battery flyout showing the Performance Power Slider set to Better performance between Best battery life and Best performance" width="361" height="469" loading="lazy" decoding="async" />
  <figcaption>Source PDF page 92: Windows 10 battery flyout displaying the Performance Power Slider in the default <em>Better performance</em> mode.</figcaption>
</figure>

<figure>
  <img src="/Tweaks-Configurations-Troubleshooting/assets/companions/windows-power-options/power-throttling-app-p97.png" alt="Windows 10 Settings Battery usage by app screen showing background power throttling checkboxes for an application" width="429" height="469" loading="lazy" decoding="async" />
  <figcaption>Source PDF page 97: Per-app background power throttling controls in Windows Settings (<em>Battery usage by app</em>).</figcaption>
</figure>

## Windows 10 vs. Windows 11 note

Windows 11 replaces the Windows 10 taskbar battery slider flyout with **Settings → System → Power & battery → Power mode** (*Best power efficiency*, *Balanced*, *Best performance*). The underlying `powercfg` overlay schemes, processor power management GUIDs, and Modern Standby policies remain supported on both Windows 10 and Windows 11.

## Official references

- [Customize the Windows performance power slider (Microsoft Learn)](https://learn.microsoft.com/en-us/windows-hardware/customize/desktop/customize-power-slider)
- [Configure processor power management (PPM) options (Microsoft Learn)](https://learn.microsoft.com/en-us/windows-hardware/customize/power-settings/configure-processor-power-management-options)
- [PowerCfg command-line options (Microsoft Learn)](https://learn.microsoft.com/en-us/windows-hardware/design/device-experiences/powercfg-command-line-options)
- [Windows Modern Standby overview (Microsoft Learn)](https://learn.microsoft.com/en-us/windows-hardware/design/device-experiences/modern-standby)
