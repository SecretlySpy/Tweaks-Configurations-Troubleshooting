---
title: Check Compact OS before changing compression
description: Interpret both read-only Compact OS query states and compare typical system-drive headroom before enabling or reversing compression.
guide: windows-compact-os
sources: ["Setups/OS Environment/Windows/Tweaks for Windows/Compact Windows.bat","Setups/OS Environment/Windows/Tweaks for Windows/Uncompact Windows.bat"]
---

<ol class="visual-path">
  <li><strong>Record free space</strong><span>Check current free space on <code>C:</code> under <strong>Settings → System → Storage</strong> before running anything.</span></li>
  <li><strong>Run read-only query</strong><span>Use <code>compact.exe /CompactOS:query</code> in an elevated Command Prompt—this checks status without changing files.</span></li>
  <li><strong>Compare before &amp; after</strong><span>Only apply compression or expansion if needed, then re-query and compare drive free space on the same volume.</span></li>
</ol>

<p class="checkpoint"><strong>Check</strong> Already in Compact state → skip re-running compression (no additional savings). Low free space → do not expand (<code>/CompactOS:never</code>) until you have several gigabytes of free headroom on <code>C:</code>.</p>

## Read-only query command

Open an elevated Command Prompt and query the current OS binary state first. **`/CompactOS:query` changes nothing on disk:**

```cmd
compact.exe /CompactOS:query
```

## Interpreting both possible query states

<div class="decision-grid">
  <div class="decision-card decision-card--ok">
    <span class="status-tag">State A · Already compressed</span>
    <h4>System is in the Compact state</h4>
    <pre>The system is in the Compact state.
It will remain in this state unless an administrator changes it.</pre>
    <p>Windows system binaries are already compressed. Running <code>Compact Windows.bat</code> again will not reclaim extra space. To revert, verify free headroom first and use <code>/CompactOS:never</code>.</p>
  </div>
  <div class="decision-card decision-card--info">
    <span class="status-tag">State B · Uncompressed</span>
    <h4>System is not in the Compact state</h4>
    <pre>The system is not in the Compact state because Windows has
determined that, it is not beneficial for this system.</pre>
    <p>OS binaries are currently uncompressed. Windows automatically decides whether Compact OS fits your storage speed and capacity—forcing compression (<code>/CompactOS:always</code>) trades slight CPU overhead for disk space.</p>
  </div>
</div>

## Illustrative before/after storage comparison

Actual savings depend on your Windows edition, installed features, and update cache. Microsoft documents roughly **1.5–2.6 GB** of reclaimed system-binary space on typical Windows 10/11 installations:

<div class="compare-grid">
  <div class="compare-card">
    <span class="status-tag">Before · Uncompressed (example)</span>
    <h4><code>C:</code> System drive baseline</h4>
    <p><strong>Compact OS query:</strong> <code>not in the Compact state</code></p>
    <p><strong>Example free space:</strong> <code>18.4 GB free</code> on a 128 GB SSD</p>
  </div>
  <div class="compare-card">
    <span class="status-tag">After · Compact OS enabled (example)</span>
    <h4><code>C:</code> System drive after <code>/CompactOS:always</code></h4>
    <p><strong>Compact OS query:</strong> <code>in the Compact state</code></p>
    <p><strong>Example free space:</strong> <code>~20.5 GB free</code> <em>(approx. +2.1 GB typical range; varies per build)</em></p>
  </div>
</div>

## Official references

- [`compact` command-line reference (Microsoft Learn)](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/compact)
- [Compact OS, single-instancing, and image optimization (Microsoft Learn)](https://learn.microsoft.com/en-us/windows-hardware/manufacture/desktop/compact-os?view=windows-11)
