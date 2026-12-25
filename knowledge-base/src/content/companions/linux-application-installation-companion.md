---
title: Modern APT package checks and Wine installation on Debian/Ubuntu
description: Preview APT candidates and dry-run installs, skip deprecated apt-key commands, and check Wine separately from the wider archived app list.
guide: linux-application-installation
sources: ["Setups/OS Environment/Linux/Troubleshooting and Tweak Guides for Linux (Debian Based)/Application Installation commands in Linux.txt"]
---

<ol class="visual-path">
  <li><strong>Identify release</strong><span>Check <code>/etc/os-release</code> so every repository matches your Debian or Ubuntu codename and architecture.</span></li>
  <li><strong>Preview with APT</strong><span>Inspect <code>apt policy</code> and simulate changes with <code>apt -s install</code> before accepting any removals.</span></li>
  <li><strong>Install &amp; verify</strong><span>After installing, verify the active binary in the same terminal (for example <code>wine --version</code>).</span></li>
</ol>

<p class="checkpoint"><strong>Check</strong> <code>Candidate: (none)</code> → verify release codename and enabled components (e.g., <code>i386</code> multiarch for Wine). GPG signature error → stop and inspect keyring files in <code>/etc/apt/keyrings/</code>.</p>

<div class="notice notice--warning companion-callout">
  <p><strong>Skip legacy <code>apt-key</code> commands in the archived transcript below.</strong> <code>apt-key</code> is deprecated and removed on modern Debian and Ubuntu releases because it trusts third-party keys globally across all repositories. Use signed keyrings stored under <code>/etc/apt/keyrings/</code> referenced with <code>[signed-by=...]</code> in repository definitions instead.</p>
</div>

## Scope note: Wine is only one part of the archived list

The preserved text file bundles install commands for several separate Linux apps (Wine, browsers, utilities, media tools, and older Ubuntu 18.04 GNOME extensions). Several older PPAs and third-party download recipes in that archive predate current Debian/Ubuntu releases—verify each package’s availability in your distribution archive first before adding external repositories.

## Sample candidate check and dry-run preview

Before modifying packages, refresh metadata, check the candidate version, and run a non-destructive simulation (`-s`):

```bash
cat /etc/os-release
sudo apt update
apt policy wine
apt -s install wine
```

<div class="terminal-sample">
  <div class="terminal-sample-head">
    <span>Expected APT candidate &amp; dry-run output (sample)</span>
    <small>Read-only preview — nothing installed yet</small>
  </div>
  <pre>$ apt policy wine
wine:
  Installed: (none)
  Candidate: 8.0~repack-4          &lt;-- Confirms a real package candidate exists
  Version table:
     8.0~repack-4 500
        500 http://deb.debian.org/debian bookworm/main amd64 Packages

$ apt -s install wine
NOTE: This is only a simulation!
0 upgraded, 12 newly installed, 0 to remove and 0 not upgraded.   &lt;-- Check "0 to remove"</pre>
  <p class="terminal-sample-note">Review the <strong>to remove</strong> count before running the real install. If the simulation proposes removing desktop or system packages, stop and resolve repository conflicts first.</p>
</div>

## Install and verify Wine

If the simulated transaction looks clean, install Wine from your distribution’s archive (or follow WineHQ’s current keyring-based Debian/Ubuntu repository guide for newer upstream branches) and confirm the binary responds:

```bash
sudo apt install wine
wine --version
```

## Official references

- [Debian `apt-key(8)` deprecation notice and keyring migration](https://manpages.debian.org/bookworm/apt/apt-key.8.en.html)
- [Debian `apt(8)` manual (policy, simulation, and package management)](https://manpages.debian.org/bookworm/apt/apt.8.en.html)
- [WineHQ official Debian &amp; Ubuntu installation guide](https://gitlab.winehq.org/wine/wine/-/wikis/Debian-Ubuntu)
