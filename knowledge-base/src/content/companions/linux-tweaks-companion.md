---
title: Check CPU scaling support before tuning
description: Read all three cpufreq sysfs values using Bash brace expansion and record baseline performance before tuning governors.
guide: linux-tweaks
sources: ["Setups/OS Environment/Linux/Troubleshooting and Tweak Guides for Linux (Debian Based)/Linux Tweaks.txt"]
---

<ol class="visual-path">
  <li><strong>Inspect policy path</strong><span>Open Bash and verify that <code>/sys/devices/system/cpu/cpufreq/policy0</code> exists on your kernel.</span></li>
  <li><strong>Read 3 scaling lines</strong><span>Query the scaling driver, allowed governors, and current governor in one read-only command.</span></li>
  <li><strong>Measure before tuning</strong><span>Benchmark the same task on the same power source and record duration and temperature before making changes.</span></li>
</ol>

<p class="checkpoint"><strong>Check</strong> If <code>policy0</code> is missing, your hardware or VM hypervisor does not expose direct <code>cpufreq</code> scaling. If a governor disappears after reboot, recheck the active driver before replaying saved tweaks.</p>

## Read-only CPU scaling query and labeled sample output

CPU frequency policies often span multiple logical cores (`policy0`, `policy1`, …). Run this read-only command in **Bash** (or Zsh):

```bash
cat /sys/devices/system/cpu/cpufreq/policy0/scaling_{driver,available_governors,governor}
```

> **Note on Bash brace expansion:** The `{driver,available_governors,governor}` syntax uses **Bash brace expansion**, which expands into three separate file paths before `cat` runs (`scaling_driver`, `scaling_available_governors`, and `scaling_governor`). Plain POSIX `/bin/sh` does not expand braces—run it in Bash or list the three paths explicitly.

<div class="terminal-sample">
  <div class="terminal-sample-head">
    <span>Sample output — mapping all 3 lines</span>
    <small>Read-only sysfs inspection</small>
  </div>
  <pre>intel_pstate              &lt;-- Line 1: scaling_driver (kernel CPU frequency driver)
performance powersave     &lt;-- Line 2: scaling_available_governors (modes this driver accepts)
powersave                 &lt;-- Line 3: scaling_governor (currently active mode)</pre>
  <p class="terminal-sample-note">Record Line 3 before testing any tweak. Only select modes listed on Line 2—for example, <code>intel_pstate</code> exposes <code>performance</code> and <code>powersave</code>, whereas <code>acpi-cpufreq</code> may also offer <code>schedutil</code> or <code>ondemand</code>.</p>
</div>

Compare the same workload on the same AC or battery state before keeping any change, and restore your recorded governor immediately if fan noise, temperatures, or battery drain worsen.

## Official references

- [Linux Kernel CPU Performance Scaling (`cpufreq`) documentation](https://docs.kernel.org/admin-guide/pm/cpufreq.html)
- [Debian `bash(1)` manual — Brace Expansion](https://manpages.debian.org/bookworm/bash/bash.1.en.html)
