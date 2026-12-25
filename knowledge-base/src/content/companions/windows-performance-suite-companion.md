---
title: Current power plan comparison, binary .pow handling, and PDF references
description: Reconciles the updated Highest and Ultra Performance PDF exports with consistent AC/DC labeling, provides independently copyable powercfg blocks, and restores all seven PDF references.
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

<ol class="visual-path">
  <li><strong>Compare AC &amp; DC</strong><span>Review both plugged-in (AC) and battery (DC) values below against your laptop’s cooling and battery budget.</span></li>
  <li><strong>Save current GUID</strong><span>Run <code>powercfg /list</code> first and record the active plan’s GUID (marked with <code>*</code>) before importing anything.</span></li>
  <li><strong>Inspect before activating</strong><span>Import one scheme, inspect its settings with <code>powercfg /query</code>, and keep your rollback GUID ready.</span></li>
</ol>

<p class="checkpoint"><strong>Check</strong> Unexpected temperatures, noise, or sleep behavior → reactivate your recorded <code>PREVIOUS_GUID</code> immediately and verify the asterisk (<code>*</code>) moved back before deleting any test plan.</p>

## Source-verified power plan comparison (AC = Plugged in, DC = On battery)

The earlier summary table in *Restored document visuals and tables* reflects older pre-update values and conflicts with the current 24-page `Highest Performance.pdf` and 23-page `Ultra Performance.pdf` exports (committed in `24a5733`, where all **149 AC and DC settings match** inside both `HPC.pow` and `UPC.pow`). On mobile screens, each setting stacks into its own card row:

| Power setting (`powercfg` alias / GUID) | `Ultimate Performance (Customized).pdf` | `Highest Performance.pdf` (`HPC.pow`) | `Ultra Performance.pdf` (`UPC.pow`) | Stock Windows Ultimate (per PDF) |
| --- | --- | --- | --- | --- |
| Processor performance boost mode (`PERFBOOSTMODE`, `be337238-…`) | AC: Efficient Aggressive (3) · DC: Efficient Aggressive (3) | AC: **Aggressive (2)** · DC: **Aggressive (2)** | AC: **Aggressive (2)** · DC: **Aggressive (2)** *(older table listed Disabled)* | AC: Aggressive (2) · DC: Aggressive (2) |
| Minimum processor state (`PROCTHROTTLEMIN`, `893dee8e-…`) | AC: 100% · DC: 100% | AC: **75%** · DC: **75%** | AC: **100%** · DC: **100%** | AC: 100% · DC: 5% |
| Maximum processor state (`PROCTHROTTLEMAX`, `bc5038f7-…`) | AC: 100% · DC: 100% | AC: 100% · DC: 100% | AC: 100% · DC: 100% | AC: 100% · DC: 100% |
| Core parking min cores (`CPMINCORES` / `CPMINCORES1`) | AC: 100% · DC: 100% | AC: **85% / 80%** · DC: **85% / 80%** | AC: **100% / 100%** · DC: **100% / 100%** | AC: 100% / 0% · DC: 100% / 0% |
| Energy performance preference (`PERFEPP`, `36687f9e-…`) | AC: 0% · DC: 0% | AC: **5%** · DC: **5%** | AC: **0%** · DC: **0%** | AC: 0% · DC: 50% |
| PCIe Link State Power Management (`ASPM`, `ee12f906-…`) | AC: Off (0) · DC: Off (0) | AC: **Off (0)** · DC: **Off (0)** | AC: **Off (0)** · DC: **Off (0)** | AC: Off (0) · DC: Max power savings (2) |
| Turn off hard disk after (`DISKIDLE`, `6738e2c4-…`) | AC: 0 s · DC: 0 s | AC: 0 s · DC: 0 s | AC: 0 s · DC: 0 s | AC: 0 s · DC: 0 s |
| AHCI Link Power Management (`0b2d69d7-…`) | AC: Active (0) · DC: Active (0) | AC: Active (0) · DC: Active (0) | AC: Active (0) · DC: Active (0) | AC: Active (0) · DC: HIPM (1) |
| Wireless Adapter Power Saving Mode (`12bbebe6-…`) | AC: Max Perf (0) · DC: Max Perf (0) | AC: Max Perf (0) · DC: Max Perf (0) | AC: Max Perf (0) · DC: Max Perf (0) | AC: Max Perf (0) · DC: Medium Power Saving (2) |
| USB selective suspend (`48e6b7a6-…`) | AC: Disabled (0) · DC: Disabled (0) | AC: **Enabled (1)** · DC: **Enabled (1)** | AC: **Disabled (0)** · DC: **Disabled (0)** | AC: Enabled (1) · DC: Enabled (1) |

## Working with binary `.pow` schemes (`HPC.pow` & `UPC.pow`)

`HPC.pow` and `UPC.pow` are binary Windows power-scheme exports, so the site shows their SHA-256 provenance instead of plain text. Run each step below from an elevated Command Prompt inside `Setups\OS Environment\Windows\Tweaks for Windows\`, replacing `PREVIOUS_GUID` and `NEW_GUID` with the actual GUIDs printed by `powercfg /list`:

**1. Record your currently active scheme (marked with `*`)**

```cmd
powercfg /list
```

**2. Import one trusted scheme (example: Highest Performance)**

```cmd
powercfg /import HPC.pow
```

*(Note: The original Ultra workflow also modifies custom registry presets separately—deleting a `.pow` scheme does not undo separate registry tweaks.)*

**3. Inspect the newly imported scheme before activating it**

```cmd
powercfg /query NEW_GUID
```

**4. Roll back to your recorded active plan**

```cmd
powercfg /setactive PREVIOUS_GUID
```

**5. Delete the inactive test plan only after verifying `PREVIOUS_GUID` is active**

```cmd
powercfg /delete NEW_GUID
```

## Subgroups in `Ultimate Performance (Customized).pdf`

The 6-page QuickCPU export is organized into 18 power-setting subgroups flattened in the plain transcript:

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
