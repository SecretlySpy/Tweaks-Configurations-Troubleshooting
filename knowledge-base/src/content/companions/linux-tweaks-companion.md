---
title: Check CPU scaling support before tuning
description: "Debian-Based Linux Tweaks · linux"
guide: linux-tweaks
sources: ["Setups/OS Environment/Linux/Troubleshooting and Tweak Guides for Linux (Debian Based)/Linux Tweaks.txt"]
---

<ol class="visual-path"><li>Identify policy</li><li>Read available modes</li><li>Compare results</li></ol>

CPU frequency policies can cover several cores. Inspect policy0 with the read-only command below. If the directory is missing, check whether the host or virtual machine exposes CPU scaling.

~~~bash
cat /sys/devices/system/cpu/cpufreq/policy0/scaling_{driver,available_governors,governor}
~~~

Read the lines in order: driver, available governors, current governor. Record the original mode. Only consider modes listed by your driver. Compare the same workload on the same power source and restore the previous mode if heat or battery use increases.

[Further reading · docs.kernel.org](https://docs.kernel.org/admin-guide/pm/cpufreq.html)
