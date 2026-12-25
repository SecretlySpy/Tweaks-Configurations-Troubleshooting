---
title: Diagnose a missing snapd socket
description: Separate missing snapd packages, inactive systemd sockets, and failed units before reinstalling, and verify both client and daemon versions.
guide: linux-troubleshooting
sources: ["Setups/OS Environment/Linux/Troubleshooting and Tweak Guides for Linux (Debian Based)/Troubleshooting.txt"]
---

<ol class="visual-path">
  <li><strong>Check package</strong><span>Run <code>apt policy snapd</code> to see whether <code>snapd</code> is installed or only listed as a candidate.</span></li>
  <li><strong>Check socket &amp; unit</strong><span>Inspect <code>snapd.socket</code> and <code>snapd.service</code> with <code>systemctl</code> to find which branch applies.</span></li>
  <li><strong>Verify client &amp; daemon</strong><span>Run <code>snap version</code> and confirm both the <code>snap</code> client and <code>snapd</code> server report versions.</span></li>
</ol>

<p class="checkpoint"><strong>Check</strong> Always diagnose the exact branch below before running blanket reinstalls or repository signature overrides from the archived transcript.</p>

## Decision tree: missing package vs. inactive socket vs. failed service

Run these read-only checks first:

```bash
apt policy snapd
systemctl status snapd.socket snapd.service
```

<div class="decision-grid">
  <div class="decision-card decision-card--info">
    <span class="status-tag">Branch 1 · Missing package</span>
    <h4><code>Installed: (none)</code></h4>
    <p><code>snapd</code> is not installed on this Debian system. Follow Snapcraft’s Debian installation guide (<code>sudo apt update &amp;&amp; sudo apt install snapd</code>), then log out and back in.</p>
  </div>
  <div class="decision-card decision-card--warn">
    <span class="status-tag">Branch 2 · Inactive socket</span>
    <h4><code>snapd.socket</code> is <code>inactive (dead)</code></h4>
    <p>The package is installed, but systemd is not listening on <code>/run/snapd.socket</code>. Enable socket activation so the daemon starts on demand:</p>
    <pre>sudo systemctl enable --now snapd.socket</pre>
  </div>
  <div class="decision-card decision-card--err">
    <span class="status-tag">Branch 3 · Failed service</span>
    <h4><code>snapd.service</code> shows <code>failed</code></h4>
    <p>Do not blindly reinstall yet. Inspect this boot’s unit logs to identify kernel, AppArmor, or mount errors first:</p>
    <pre>journalctl -b -u snapd.service</pre>
  </div>
</div>

## Expected `snap version` output when healthy

After `snapd.socket` is `active (listening)` (and you have started a fresh login session if newly installed), run `snap version`. Both the `snap` client and `snapd` daemon lines should show real version numbers (not `unavailable`):

<div class="terminal-sample">
  <div class="terminal-sample-head">
    <span>snap version (healthy output sample)</span>
    <small>Client + daemon verified</small>
  </div>
  <pre>snap    2.63+...
snapd   2.63+...       &lt;-- Confirms communication over /run/snapd.socket works
series  16
debian  12
kernel  6.1.0-...</pre>
  <p class="terminal-sample-note">If <code>snapd</code> still prints <code>unavailable</code> while <code>snapd.socket</code> is listening, confirm your user session can reach the socket and recheck <code>journalctl -b -u snapd.service</code>.</p>
</div>

## Official references

- [Installing Snap on Debian (Snapcraft Docs)](https://snapcraft.io/docs/installing-snap-on-debian/)
- [Debian `systemctl(1)` manual](https://manpages.debian.org/bookworm/systemd/systemctl.1.en.html)
- [Debian `journalctl(1)` manual](https://manpages.debian.org/bookworm/systemd/journalctl.1.en.html)
