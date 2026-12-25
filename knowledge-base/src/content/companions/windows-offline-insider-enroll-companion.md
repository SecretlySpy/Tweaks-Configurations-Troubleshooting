---
title: Use the supported Windows Insider enrollment path
description: Prioritize official Windows Settings Insider enrollment and review dated channel stability and clean-install exit conditions.
guide: windows-offline-insider-enroll
sources: ["Setups/OS Environment/Windows/Tweaks for Windows/OfflineInsiderEnroll.cmd"]
---

<ol class="visual-path">
  <li><strong>Use a backed-up test PC</strong><span>Back up personal files and confirm recovery media before joining any Windows preview channel.</span></li>
  <li><strong>Enroll in Windows Settings</strong><span>Open <strong>Settings → Windows Update → Windows Insider Program</strong> and link your registered account.</span></li>
  <li><strong>Check channel &amp; exit rules</strong><span>Match the channel’s stability and clean-install exit requirements below before restarting.</span></li>
</ol>

<p class="checkpoint"><strong>Check</strong> If Insider channels appear disabled or missing, check optional diagnostic data settings and organization policies before falling back to unsupported scripts.</p>

<div class="notice notice--warning companion-callout">
  <p><strong>Use Microsoft’s built-in Settings enrollment first.</strong> The archived <code>OfflineInsiderEnroll.cmd</code> script modifies undocumented Windows Update registry keys to join Insider rings without signing into a Microsoft account and carries no Microsoft support guarantee across current Windows 11 builds.</p>
</div>

## Official enrollment workflow

1. Open **Settings → Privacy & security → Diagnostics & feedback** and confirm **Send optional diagnostic data** is enabled (required for official Insider flighting).
2. Open **Settings → Windows Update → Windows Insider Program → Get started**.
3. Link the Microsoft or Entra ID account registered with the Windows Insider Program.
4. Pick a channel below, restart when prompted, run Windows Update, and confirm the installed build in `winver`.

## Channel selection and exit conditions (verified 2026-12-25)

<div class="ui-frame">
  <div class="ui-frame-bar">
    <span>Settings → Windows Update → Windows Insider Program → Choose your Insider settings</span>
    <span class="ui-frame-badge">Verified 2026-12-25</span>
  </div>
  <div class="decision-grid">
    <div class="decision-card decision-card--err">
      <span class="status-tag">Canary Channel</span>
      <h4>Earliest platform previews</h4>
      <p>Highest build numbers and breaking changes. <strong>Exit condition:</strong> Switching to a lower channel or leaving Insider requires a <strong>clean installation of Windows</strong>.</p>
    </div>
    <div class="decision-card decision-card--warn">
      <span class="status-tag">Dev Channel</span>
      <h4>Early incubating features</h4>
      <p>Tied to active feature development; switching down is only possible during narrow build-overlap windows. <strong>Exit condition:</strong> Usually requires a <strong>clean installation</strong> to return to retail.</p>
    </div>
    <div class="decision-card decision-card--info">
      <span class="status-tag">Beta Channel</span>
      <h4>Upcoming release validation</h4>
      <p>Closer to general release and more reliable than Dev/Canary. <strong>Exit condition:</strong> Queue <em>Unenroll this device when the next version of Windows releases</em> (clean install only if you must leave immediately).</p>
    </div>
    <div class="decision-card decision-card--ok">
      <span class="status-tag">Release Preview</span>
      <h4>Final pre-release builds</h4>
      <p>Lowest risk; official preview of upcoming cumulative and annual updates. <strong>Exit condition:</strong> Turn on <em>Unenroll this device when the next version of Windows releases</em> to return smoothly to retail without wiping.</p>
    </div>
  </div>
</div>

## Official references

- [Get started with the Windows Insider Program (Microsoft Learn)](https://learn.microsoft.com/en-us/windows-insider/get-started)
- [Understand Windows Insider Program channels and flighting (Microsoft Learn)](https://learn.microsoft.com/en-us/windows-insider/flighting)
- [Windows Insider Flight Hub — current channel builds (Microsoft Learn)](https://learn.microsoft.com/en-us/windows-insider/flight-hub/)
- [Leave the Windows Insider Program (Microsoft)](https://www.microsoft.com/en-us/windowsinsider/leave-program)
