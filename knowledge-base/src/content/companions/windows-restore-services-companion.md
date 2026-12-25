---
title: Diagnose one Windows service at a time
description: Compare live service STATE against configured START_TYPE side by side and keep bulk batch resets secondary.
guide: windows-restore-services
sources: ["Setups/OS Environment/Windows/Tweaks for Windows/Restore Windows Services To Default Settings.bat"]
---

<ol class="visual-path">
  <li><strong>Copy service name</strong><span>Open the affected service’s Properties in <code>services.msc</code> and record its exact <strong>Service name</strong> (not display name).</span></li>
  <li><strong>Compare state vs. startup</strong><span>Run <code>sc.exe query</code> alongside <code>sc.exe qc</code> to separate current runtime state from configured startup type.</span></li>
  <li><strong>Check dependencies</strong><span>Inspect the <strong>Dependencies</strong> tab and System Event Log before altering one service—keep blanket batch resets last.</span></li>
</ol>

<p class="checkpoint"><strong>Check</strong> A <code>STOPPED</code> service is completely normal when <code>START_TYPE</code> is <code>3 DEMAND_START</code> (Manual / Trigger Start). Only change a startup mode when it mismatches your Windows build and blocks a needed feature.</p>

<div class="notice notice--warning companion-callout">
  <p><strong>Keep bulk service restoration secondary.</strong> The archived <code>Restore Windows Services To Default Settings.bat</code> script rewrites dozens of services in one pass, and default startup modes vary across Windows 10/11 editions, optional features, and installed hardware drivers. Diagnose and restore one affected service at a time first.</p>
</div>

## Read-only diagnostic: runtime state vs. startup type side by side

Always type `sc.exe` explicitly (in PowerShell, bare `sc` aliases `Set-Content`). Compare both read-only queries on the same service (shown with Windows Update, `wuauserv`):

```cmd
sc.exe query wuauserv
sc.exe qc wuauserv
```

<div class="compare-grid">
  <div class="compare-card">
    <span class="status-tag">Runtime activity · sc.exe query</span>
    <h4>Is it running right now?</h4>
    <div class="terminal-sample">
      <div class="terminal-sample-head">
        <span>sc.exe query wuauserv</span>
        <small>Live state</small>
      </div>
      <pre>SERVICE_NAME: wuauserv
  TYPE      : 30  WIN32
  STATE     : 1  STOPPED       &lt;-- Idle right now (normal for Manual)
  WIN32_EXIT_CODE : 0  (0x0)</pre>
    </div>
  </div>
  <div class="compare-card">
    <span class="status-tag">Configuration · sc.exe qc</span>
    <h4>How is it configured to start?</h4>
    <div class="terminal-sample">
      <div class="terminal-sample-head">
        <span>sc.exe qc wuauserv</span>
        <small>Startup type &amp; dependencies</small>
      </div>
      <pre>SERVICE_NAME: wuauserv
  START_TYPE   : 3  DEMAND_START   &lt;-- Manual / Trigger-Start
  DEPENDENCIES : rpcss             &lt;-- Must work first
  SERVICE_START_NAME : LocalSystem</pre>
    </div>
  </div>
</div>

## Interpreting startup types before making changes

<div class="decision-grid">
  <div class="decision-card decision-card--ok">
    <span class="status-tag">3 · DEMAND_START (Manual)</span>
    <h4><code>STOPPED</code> is expected</h4>
    <p>Windows launches the service only when a feature, app, or scheduled trigger requests it. Do not force it to Automatic just because it shows Stopped.</p>
  </div>
  <div class="decision-card decision-card--warn">
    <span class="status-tag">2 · AUTO_START</span>
    <h4>Check Event Log if stopped</h4>
    <p>An Automatic service that is Stopped with a non-zero exit code may have a failed dependency (listed under <code>DEPENDENCIES</code>) or a recorded error in <strong>Event Viewer → Windows Logs → System</strong>.</p>
  </div>
  <div class="decision-card decision-card--err">
    <span class="status-tag">4 · DISABLED</span>
    <h4>Blocked from starting</h4>
    <p>If an essential service was intentionally disabled earlier and now breaks a Windows feature, record its current state first and restore only that single service to its documented default (for example <code>sc.exe config wuauserv start= demand</code>).</p>
  </div>
</div>

## Official references

- [`sc.exe query` command reference (Microsoft Learn)](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/sc-query)
- [`sc.exe config` startup modes reference (Microsoft Learn)](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/sc-config)
- [Windows Services overview (Microsoft Learn)](https://learn.microsoft.com/en-us/windows/win32/services/services)
