---
title: Investigate a blocked app safely via Protection history
description: Review blocked items safely in Windows Security Protection history and keep unknown binaries quarantined instead of disabling global protection.
guide: windows-security-off
sources: ["Setups/OS Environment/Windows/Tweaks for Windows/Security Off.bat","Setups/OS Environment/Windows/Tweaks for Windows/Disable Windows Security.reg","Setups/OS Environment/Windows/Tweaks for Windows/Easy Access.bat"]
---

<ol class="visual-path">
  <li><strong>Inspect the event</strong><span>Open <strong>Windows Security → Virus &amp; threat protection → Protection history</strong> and match the exact timestamp and file path.</span></li>
  <li><strong>Verify provenance</strong><span>Confirm whether the file came directly from an official signed publisher release or an unknown archive.</span></li>
  <li><strong>Keep protection on</strong><span>Keep unknown files quarantined—never disable global Windows Security just to unblock one mystery binary.</span></li>
</ol>

<p class="checkpoint"><strong>Check</strong> If the same detection returns after downloading a fresh official copy, record the threat name and timestamp and contact the publisher or your IT administrator with protection enabled.</p>

<div class="notice notice--warning companion-callout">
  <p><strong>Use Protection history instead of the archived disablement bundle below.</strong> Running <code>Security Off.bat</code> or <code>Disable Windows Security.reg</code> lowers defense across the entire operating system and leaves unrelated browsers, downloads, and documents unprotected.</p>
</div>

## Redacted Protection history event example

Before taking any action, expand the matching entry under **Windows Security → Protection history** and inspect every field:

<div class="ui-frame">
  <div class="ui-frame-bar">
    <span>Windows Security → Protection history (expanded entry)</span>
    <span class="ui-frame-badge">Redacted example</span>
  </div>
  <div class="terminal-sample">
    <div class="terminal-sample-head">
      <span>Threat quarantined · Severe</span>
      <small>Date/time: 2026-12-25 10:12 AM</small>
    </div>
    <pre>Detected : PUA:Win32/ExamplePacker          &lt;-- Exact threat / PUA classification
Status   : Quarantined                      &lt;-- Safe: isolated, cannot execute
Affected : file: C:\Users\&lt;user&gt;\Downloads\unknown-tool.exe
Actions  : [Remove]   [Restore (only if verified safe)]</pre>
    <p class="terminal-sample-note">Match both the <strong>timestamp</strong> and the <strong>Affected item path</strong> to the file you intentionally ran. If you do not recognize the path or binary, keep it quarantined or choose <strong>Remove</strong>.</p>
  </div>
</div>

## Decision guide: quarantine vs. verified false positive

<div class="decision-grid">
  <div class="decision-card decision-card--err">
    <span class="status-tag">Unknown / unsigned file</span>
    <h4>Keep quarantined or Remove</h4>
    <p>Do not restore files downloaded from unverified mirrors, repackaged archives, or activators. Leave the item in quarantine or select <strong>Remove</strong>, then run a fresh scan.</p>
  </div>
  <div class="decision-card decision-card--warn">
    <span class="status-tag">Suspected false positive</span>
    <h4>Verify publisher &amp; hash</h4>
    <p>Re-download directly from the vendor’s official website, verify the code signature or SHA-256 checksum, and report suspected false positives to the vendor or your security administrator rather than turning off Windows Security globally.</p>
  </div>
  <div class="decision-card decision-card--ok">
    <span class="status-tag">Managed workstation</span>
    <h4>Escalate to IT</h4>
    <p>On work or school PCs, Protection history policies and exclusions are centrally governed. Send the detection name, timestamp, and file path to your administrator.</p>
  </div>
</div>

## Official references

- [View and manage Protection history in Windows Security (Microsoft Support)](https://support.microsoft.com/en-us/windows/security/windows-security/protection-history-in-the-windows-security-app)
- [Stay protected with Windows Security (Microsoft Support)](https://support.microsoft.com/en-us/windows/security/windows-security/stay-protected-with-the-windows-security-app)
