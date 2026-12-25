---
title: Verify Windows protection status and scan results separately
description: Verify active Defender real-time protection status separately from on-demand Quick scan results after recovery.
guide: windows-security-on
sources: ["Setups/OS Environment/Windows/Tweaks for Windows/Security On.bat","Setups/OS Environment/Windows/Tweaks for Windows/Enable Windows Security.reg","Setups/OS Environment/Windows/Tweaks for Windows/Basic Protection Against to Unauthorized Access.bat"]
---

<ol class="visual-path">
  <li><strong>Check active provider</strong><span>Confirm Microsoft Defender (or your chosen security suite) is active and real-time protection is <code>True</code>.</span></li>
  <li><strong>Update definitions</strong><span>Install the latest Security Intelligence updates and confirm the update timestamp is current.</span></li>
  <li><strong>Run &amp; review scan</strong><span>Run a Quick scan and inspect <strong>Protection history</strong>—treat scan results separately from active-protection status.</span></li>
</ol>

<p class="checkpoint"><strong>Check</strong> A completed batch script or a Quick scan reporting <em>0 threats found</em> does <strong>not</strong> prove Real-Time Protection, Tamper Protection, or Firewall controls are turned on—verify both checks independently below.</p>

## Check 1 vs. Check 2: active protection status ≠ scan result

Use PowerShell to check active Microsoft Defender controls directly, then verify your scan result separately in Windows Security:

```powershell
Get-MpComputerStatus | Select-Object AntivirusEnabled, RealTimeProtectionEnabled, IsTamperProtected, AntivirusSignatureLastUpdated
```

<div class="compare-grid">
  <div class="compare-card">
    <span class="status-tag">Check 1 · Active protection state</span>
    <h4>Confirm real-time controls are enabled</h4>
    <div class="terminal-sample">
      <div class="terminal-sample-head">
        <span>Get-MpComputerStatus (healthy sample)</span>
        <small>Read-only PowerShell check</small>
      </div>
      <pre>AntivirusEnabled              : True
RealTimeProtectionEnabled     : True
IsTamperProtected             : True
AntivirusSignatureLastUpdated : 2026-12-25 08:30:00</pre>
      <p class="terminal-sample-note">Each field must be verified independently. If <code>RealTimeProtectionEnabled</code> reads <code>False</code> (or Defender is in passive mode behind another antivirus), re-enable protection in Windows Security or check your active security provider.</p>
    </div>
  </div>
  <div class="compare-card">
    <span class="status-tag">Check 2 · On-demand scan result</span>
    <h4>Confirm no active threats remain</h4>
    <div class="ui-frame">
      <div class="ui-frame-bar">
        <span>Windows Security → Virus &amp; threat protection</span>
        <span class="ui-frame-badge">Separate check</span>
      </div>
      <p><strong>Current threats:</strong> <code>0 threats found</code> · Last scan: <em>Quick scan</em> (confirm today’s timestamp).</p>
      <p><strong>Protection history:</strong> Confirm no pending <em>Action needed</em> items remain unresolved.</p>
      <p><strong>Why separate?</strong> An on-demand scan can finish cleanly even if Real-Time Protection is paused or disabled—always confirm Check 1 <em>and</em> Check 2.</p>
    </div>
  </div>
</div>

If your device is managed by an organization or uses a third-party antivirus suite, confirm active status and update schedules through that provider’s console or your IT administrator before applying registry recovery scripts.

## Official references

- [`Get-MpComputerStatus` PowerShell reference (Microsoft Learn)](https://learn.microsoft.com/en-us/powershell/module/defender/get-mpcomputerstatus)
- [Microsoft Defender Antivirus in Windows (Microsoft Learn)](https://learn.microsoft.com/en-us/defender-endpoint/microsoft-defender-antivirus-windows)
- [Protection history in the Windows Security app (Microsoft Support)](https://support.microsoft.com/en-us/windows/security/windows-security/protection-history-in-the-windows-security-app)
