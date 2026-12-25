---
title: Check a Xiaomi device before changing packages
description: Verify ADB authorization state, identify the exact MIUI or HyperOS build, and inspect packages read-only before changing anything.
guide: android-xiaomi-tweaks
sources: ["Setups/OS Environment/Android/Tweaks for Android/Xiaomi.txt"]
---

<ol class="visual-path">
  <li><strong>Connect &amp; authorize</strong><span>Use a data-capable USB cable, unlock the phone, and approve USB debugging only on a trusted workstation.</span></li>
  <li><strong>Confirm serial &amp; state</strong><span>Run <code>adb devices</code> and continue only when your target serial reports <code>device</code>.</span></li>
  <li><strong>Match OS build</strong><span>Record your exact MIUI or HyperOS version and verify package names on the device before touching anything.</span></li>
</ol>

<p class="checkpoint"><strong>Check</strong> Package names vary across MIUI 12–14 and HyperOS regional builds (exact build untested per device). Keep system, launcher, telephony, and connectivity packages intact, and prefer reversible toggles in <strong>Settings → Apps</strong>.</p>

## Redacted `adb devices` states and next action

Run `adb devices` in your workstation terminal and match the status next to your phone’s serial number:

<div class="terminal-sample">
  <div class="terminal-sample-head">
    <span>adb devices (redacted sample output)</span>
    <small>Read-only connection check</small>
  </div>
  <pre>List of devices attached
a1b2c3d4    unauthorized   &lt;-- Phone has not approved this workstation’s RSA key
e5f6g7h8    offline        &lt;-- USB data link or adbd handshake dropped
90ab12cd    device         &lt;-- Authorized and ready for read-only package inspection</pre>
  <p class="terminal-sample-note">If more than one line appears, disconnect unrelated phones or emulators—or pass <code>-s &lt;serial&gt;</code>—so commands never hit the wrong device.</p>
</div>

<div class="decision-grid">
  <div class="decision-card decision-card--warn">
    <span class="status-tag">unauthorized</span>
    <h4>Approve RSA prompt</h4>
    <p>Unlock the phone screen, verify the computer’s RSA key fingerprint on the <em>Allow USB debugging?</em> dialog, and tap <strong>Allow</strong>. Re-run <code>adb devices</code>.</p>
  </div>
  <div class="decision-card decision-card--err">
    <span class="status-tag">offline</span>
    <h4>Reset USB link</h4>
    <p>Swap to a data-capable cable, toggle USB mode to <strong>File Transfer</strong>, or restart ADB with <code>adb kill-server</code> followed by <code>adb start-server</code>.</p>
  </div>
  <div class="decision-card decision-card--ok">
    <span class="status-tag">device</span>
    <h4>Inspect build &amp; packages</h4>
    <p>Record your MIUI/HyperOS build under <strong>Settings → About phone</strong>, then inspect installed names read-only before considering any change.</p>
  </div>
</div>

## Read-only build and package inspection

Once `adb devices` shows a single authorized `device`, record the OS build and list matching packages without modifying anything:

```bash
adb shell getprop ro.miui.ui.version.name
adb shell getprop ro.build.display.id
adb shell pm list packages
```

Compare every package name from the archived Xiaomi list against your own `pm list packages` output before acting. Removing or disabling core MIUI/HyperOS framework services can cause bootloops or break Find Device, Wi-Fi, or system updates.

## Official reference

- [Android Debug Bridge (`adb`) documentation (Android Developers)](https://developer.android.com/tools/adb)
