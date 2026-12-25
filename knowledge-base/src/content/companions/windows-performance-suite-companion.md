---
title: Current power plan comparison, binary .pow handling, and PDF references
description: Reconciles the updated Highest and Ultra Performance PDF exports against the earlier comparison table, documents binary .pow import/rollback commands, and restores all seven PDF references.
guide: windows-performance-suite
sources:
  - Setups/OS Environment/Windows/Tweaks for Windows/Highest Performance.pdf
  - Setups/OS Environment/Windows/Tweaks for Windows/Ultra Performance.pdf
  - Setups/OS Environment/Windows/Troubleshooting and Tweak Guides for Windows/Ultimate Performance (Customized).pdf
  - Setups/OS Environment/Windows/Tweaks for Windows/HPC.pow
  - Setups/OS Environment/Windows/Tweaks for Windows/UPC.pow
keywords: [HPC.pow, UPC.pow, powercfg, Highest Performance, Ultra Performance, Ultimate Performance, PERFBOOSTMODE, PROCTHROTTLEMIN, CPMINCORES, PERFEPP, ASPM]
platforms: [windows]
category: tweaks
---

<ol class="visual-path"><li>Compare plans</li><li>Record plan</li><li>Verify import</li></ol>


## Source-verified power plan comparison (reconciling table conflicts)

The earlier summary table in *Restored document visuals and tables* reflects older pre-update values and conflicts with the current 24-page `Highest Performance.pdf` and 23-page `Ultra Performance.pdf` exports (committed in `24a5733`, where all **149 AC and DC settings match** inside both `HPC.pow` and `UPC.pow`). The verified values directly from the three current PDFs are:

| Power setting (`powercfg` alias / GUID) | `Ultimate Performance (Customized).pdf` (AC / DC) | `Highest Performance.pdf` (`HPC.pow`, AC & DC) | `Ultra Performance.pdf` (`UPC.pow`, AC & DC) | Stock Windows Ultimate (per PDF comparison) |
| --- | --- | --- | --- | --- |
| Processor performance boost mode (`PERFBOOSTMODE`, `be337238-…`) | Efficient Aggressive (3) / Efficient Aggressive (3) | **Aggressive (2)** | **Aggressive (2)** *(earlier table listed Disabled)* | Aggressive (2) |
| Minimum processor state (`PROCTHROTTLEMIN`, `893dee8e-…`) | 100% / 100% | **75%** *(AC & DC)* | **100%** *(AC & DC)* | AC 100% / DC 5% |
| Maximum processor state (`PROCTHROTTLEMAX`, `bc5038f7-…`) | 100% / 100% | 100% | 100% | 100% |
| Core parking min cores (`CPMINCORES` / `CPMINCORES1`) | 100% / 100% | **85% / 80%** | **100% / 100%** | 100% / 0% |
| Energy performance preference (`PERFEPP`, `36687f9e-…`) | 0% / 0% | **5%** | **0%** | AC 0% / DC 50% |
| PCIe Link State Power Management (`ASPM`, `ee12f906-…`) | Off (0) / Off (0) | **Off (0)** *(AC & DC)* | **Off (0)** *(AC & DC)* | AC Off (0) / DC Maximum power savings (2) |
| Turn off hard disk after (`DISKIDLE`, `6738e2c4-…`) | 0 s / 0 s | 0 s | 0 s | 0 s |
| AHCI Link Power Management (`0b2d69d7-…`) | Active (0) / Active (0) | Active (0) | Active (0) | AC Active (0) / DC HIPM (1) |
| Wireless Adapter Power Saving Mode (`12bbebe6-…`) | Maximum Performance (0) | Maximum Performance (0) | Maximum Performance (0) | AC Max Perf (0) / DC Medium Power Saving (2) |
| USB selective suspend (`48e6b7a6-…`) | Disabled (0) / Disabled (0) | **Enabled (1)** | **Disabled (0)** | Enabled (1) |

## Working with the binary `.pow` schemes (`HPC.pow` & `UPC.pow`)

`HPC.pow` and `UPC.pow` are binary Windows power-scheme exports, so the website displays their SHA-256 provenance rather than a plain-text transcript. Use an elevated Command Prompt in the `Setups\OS Environment\Windows\Tweaks for Windows\` directory:

```cmd
:: List existing power schemes before importing
powercfg /list

:: Import Highest Performance alone
powercfg /import HPC.pow

:: Import Ultra Performance with its two custom 0% threshold presets (without running the rest of Performance.bat)
Performance.bat -ImportOnly

:: Inspect every active setting of an imported scheme by GUID
powercfg /query <SCHEME_GUID>

:: Switch away first, then remove an imported scheme to roll back
powercfg /setactive <OTHER_SCHEME_GUID>
powercfg /delete <IMPORTED_SCHEME_GUID>
```

## Subgroups in `Ultimate Performance (Customized).pdf`

The 6-page QuickCPU export (`Ultimate Performance (Customized).pdf`) is organized into 18 power-setting subgroups flattened in the plain transcript:

1. **Page 1:** Battery · Desktop background settings · Display · Energy Saver settings · Graphics settings · Hard disk (part 1)
2. **Page 2:** Hard disk (part 2, NVMe APST/NOPPME) · Idle Resiliency · Intel(R) Graphics Settings · Internet Explorer · Interrupt Steering Settings
3. **Pages 3–5:** Multimedia settings · PCI Express · Power buttons and lid · Presence Aware Power Behavior · Processor power management (core parking, frequency scaling, boost mode, heterogeneous scheduling)
4. **Page 6:** Sleep · USB settings · Wireless Adapter Settings

## Restored PDF URI references (`Highest Performance.pdf` & `Ultra Performance.pdf`)

Both power-plan reports include seven clickable PDF URI annotations omitted from the web guide’s reference list:

- [Microsoft PowerCfg command-line options](https://learn.microsoft.com/en-us/windows-hardware/design/device-experiences/powercfg-command-line-options)
- [Win32 `PowerReadACDefaultIndex` API (Microsoft Learn)](https://learn.microsoft.com/en-us/windows/win32/api/powrprof/nf-powrprof-powerreadacdefaultindex)
- [Quick CPU General Performance Settings](https://coderbag.com/product/quickcpu/docs/general-performance-settings)
- [Quick CPU Release Notes Archive](https://coderbag.com/product/quickcpu/release-notes/archive)
- [Bitsum Highest Performance power plan](https://bitsum.com/bhp/)
- [Bitsum ParkControl](https://bitsum.com/parkcontrol/)
- [Process Lasso 12.4 E-core icons and updates](https://bitsum.com/product-update/process-lasso-12-4-e-core-icons-and-more/)
