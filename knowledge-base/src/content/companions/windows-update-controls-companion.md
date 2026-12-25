---
title: Schedule Windows updates cleanly and distinguish active hours from policy controls
description: Manage restarts with Active hours, check for organization-managed policies, and separate restart scheduling from registry policy restoration.
guide: windows-update-controls
sources: ["Setups/OS Environment/Windows/Tweaks for Windows/Disable Windows Update.reg","Setups/OS Environment/Windows/Tweaks for Windows/Enable Windows Update.reg"]
---

<ol class="visual-path">
  <li><strong>Check management first</strong><span>Look for a <em>Some settings are managed by your organization</em> banner in Windows Update before editing local policies.</span></li>
  <li><strong>Set Active hours</strong><span>Configure restart-free working hours in Settings instead of turning off security updates via registry files.</span></li>
  <li><strong>Verify after restart</strong><span>Confirm the pending update completed cleanly under <strong>Settings → Windows Update → Update history</strong>.</span></li>
</ol>

<p class="checkpoint"><strong>Check</strong> Active hours control <em>when</em> Windows restarts—they do not restore or remove Windows Update policy keys, and organization compliance deadlines override personal active hours.</p>

## Visual guide: restart scheduling vs. managed-device policy check

Use these two distinct screens/checks so you never confuse personal restart scheduling with Group Policy / MDM enforcement:

<div class="compare-grid">
  <div class="compare-card">
    <span class="status-tag">Personal PC · Active hours</span>
    <h4>Settings → Windows Update → Advanced options → Active hours</h4>
    <div class="ui-frame">
      <div class="ui-frame-bar">
        <span>Active hours (Windows 11 Settings)</span>
        <span class="ui-frame-badge">Restart scheduling</span>
      </div>
      <p><strong>Adjust active hours:</strong> <code>Manually</code> (or <em>Automatically based on device activity</em>)</p>
      <p><strong>Start time:</strong> <code>8:00 AM</code> · <strong>End time:</strong> <code>11:00 PM</code> <em>(up to 18 hours)</em></p>
      <p><strong>Result:</strong> Windows downloads patches in the background and schedules automatic restarts outside your active window—without disabling security updates.</p>
    </div>
  </div>
  <div class="compare-card">
    <span class="status-tag">Managed PC · Policy check</span>
    <h4>Check for organization policies first</h4>
    <div class="ui-frame">
      <div class="ui-frame-bar">
        <span>Windows Update → Configured update policies</span>
        <span class="ui-frame-badge">Read-only check</span>
      </div>
      <p><strong>UI banner:</strong> Look for <em>Some settings are managed by your organization</em> → click <strong>View configured update policies</strong>.</p>
      <p><strong>CLI check (read-only):</strong></p>
      <pre>gpresult /r</pre>
      <p>Organization GPO/MDM update deadlines override local Active hours and overwrite manual registry edits at the next policy refresh.</p>
    </div>
  </div>
</div>

## Active hours vs. policy restoration (archived `.reg` files)

<div class="decision-grid">
  <div class="decision-card decision-card--ok">
    <span class="status-tag">Avoid sudden reboots</span>
    <h4>Use Active hours &amp; Pause updates</h4>
    <p>Set Active hours (or temporarily pause updates for up to 5 weeks in Settings) when you want uninterrupted work without disabling critical security patches.</p>
  </div>
  <div class="decision-card decision-card--warn">
    <span class="status-tag">Undo an earlier registry block</span>
    <h4>Policy restoration (<code>Enable Windows Update.reg</code>)</h4>
    <p>Active hours will <strong>not</strong> undo an earlier registry block under <code>HKLM\SOFTWARE\Policies\Microsoft\Windows\WindowsUpdate</code>. On a personal PC where <code>Disable Windows Update.reg</code> was previously applied, review and restore those policy keys first (and avoid re-applying the disable file on internet-connected machines).</p>
  </div>
</div>

## Official references

- [Keep your PC up to date with Active hours (Microsoft Support)](https://support.microsoft.com/en-us/windows/deployment/updates-lifecycle/keep-your-pc-up-to-date-with-active-hours)
- [Manage device restarts after updates (Microsoft Learn)](https://learn.microsoft.com/en-us/windows/deployment/update/waas-restart)
- [Manage additional Windows Update settings and registry policies (Microsoft Learn)](https://learn.microsoft.com/en-us/windows/deployment/update/waas-wu-settings)
- [`gpresult` command reference (Microsoft Learn)](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/gpresult)
