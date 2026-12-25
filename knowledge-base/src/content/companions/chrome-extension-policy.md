---
title: Require an extension on managed Chrome
description: Map the original Windows registry example to Chrome’s documented force-install policy and verify the result.
sources:
  - Setups/Softwares_Apps_Extensions Configurations/Enforce Extension on Google Chrome.txt
keywords: [Chrome, extension, Chrome Enterprise, ExtensionInstallForcelist, policy, registry]
platforms: [windows]
category: application-setup
---

<ol class="visual-path">
  <li><strong>Confirm scope</strong><span>Verify you administer the browser and record any existing <code>ExtensionInstallForcelist</code> entries.</span></li>
  <li><strong>Assign policy</strong><span>Add one numbered <code>extension-ID;update-URL</code> entry via GPO, MDM, or policy registry key.</span></li>
  <li><strong>Verify two screens</strong><span>Reload and confirm <code>OK</code> in <code>chrome://policy</code>, then confirm the locked badge in <code>chrome://extensions</code>.</span></li>
</ol>

<p class="checkpoint"><strong>Check</strong> If <code>chrome://policy</code> shows <em>Error</em> or <em>Conflict</em>, check the controlling GPO or MDM source before adding a second local registry key.</p>

## Verification screens: what to look for

Use both Chrome diagnostic pages in sequence so you confirm both **policy delivery** and **extension enforcement**:

<div class="ui-frame">
  <div class="ui-frame-bar">
    <span>Screen 1 · <code>chrome://policy</code> (after clicking <strong>Reload policies</strong>)</span>
    <span class="ui-frame-badge">Redacted example</span>
  </div>
  <div class="terminal-sample">
    <div class="terminal-sample-head">
      <span>Filter: ExtensionInstallForcelist</span>
      <small>Expected status: OK</small>
    </div>
    <pre>Policy name  : ExtensionInstallForcelist
Policy value : ["&lt;32-char-approved-extension-id&gt;;https://clients2.google.com/service/update2/crx"]
Applies to   : Machine
Level        : Mandatory
Source       : Platform
Status       : OK</pre>
    <p class="terminal-sample-note">Confirm the exact 32-character extension ID, <strong>Mandatory</strong> level, and <strong>OK</strong> status. If the row is missing, check <em>Show policies with no value set</em> to confirm the policy name is recognized.</p>
  </div>
</div>

<div class="compare-grid">
  <div class="compare-card">
    <span class="status-tag">Screen 1 · chrome://policy</span>
    <h4>Reload &amp; inspect status</h4>
    <p>Open <code>chrome://policy</code>, select <strong>Reload policies</strong>, and type <code>ExtensionInstallForcelist</code> into the filter bar. Confirm <strong>Source</strong> matches your management tool and <strong>Status</strong> reads <code>OK</code>.</p>
  </div>
  <div class="compare-card">
    <span class="status-tag">Screen 2 · chrome://extensions</span>
    <h4>Confirm locked enforcement</h4>
    <p>Open <code>chrome://extensions</code> and locate the extension card. A force-installed extension shows the building icon (<em>Installed by enterprise policy</em>) with the enable toggle locked on and no Remove button.</p>
  </div>
</div>

## Step-by-step procedure

Use this procedure only on a Chrome installation you administer. Force-installed extensions cannot be disabled or removed by standard users, so verify the publisher and exact extension ID before deploying.

1. **Record baseline entries:** Back up existing Chrome extension policies so new entries do not overwrite other administrators’ assignments.
2. **Configure `ExtensionInstallForcelist`:** In Group Policy, MDM, or the Windows policy key `HKLM\SOFTWARE\Policies\Google\Chrome\ExtensionInstallForcelist`, add one numbered string value (`1`, `2`, …) per approved extension.
3. **Format each value as `extension-ID;update-URL`:** For Chrome Web Store extensions, use `https://clients2.google.com/service/update2/crx` as the update URL. Treat the two extension IDs in the archived text note as historical source records—verify they remain listed and approved before deploying either.
4. **Verify in `chrome://policy`:** Click **Reload policies** and verify `ExtensionInstallForcelist` displays your entry with status `OK`.
5. **Verify in `chrome://extensions`:** Confirm the extension installed cleanly and displays the policy-managed icon.
6. **Rollback:** Remove only the numbered entry you added through the same management channel, leave other administrators’ entries intact, and click **Reload policies** at `chrome://policy`.

## Official references

- [Chrome Enterprise policy reference: `ExtensionInstallForcelist`](https://chromeenterprise.google/policies/#ExtensionInstallForcelist)
- [Set Chrome app and extension policies on Windows (Google Chrome Enterprise Help)](https://support.google.com/chrome/a/answer/7532015?hl=en)
- [View a device’s current Chrome policies at `chrome://policy` (Google Chrome Enterprise Help)](https://support.google.com/chrome/a/answer/9116814)
