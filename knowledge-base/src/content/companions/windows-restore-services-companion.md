---
title: Diagnose one Windows service at a time
description: "Restore Windows Services to Default Settings · windows"
guide: windows-restore-services
sources: ["Setups/OS Environment/Windows/Tweaks for Windows/Restore Windows Services To Default Settings.bat"]
---

<ol class="visual-path"><li>Find service name</li><li>Read state</li><li>Check dependencies</li></ol>

In services.msc, open the affected service and record its service name and startup type. The command below uses Windows Update as an example. Use sc.exe explicitly in PowerShell.

~~~cmd
sc.exe query wuauserv
~~~

STATE shows current activity. A stopped service can be normal for demand start. Check Dependencies and the System event log for the failure time. Compare with a matching Windows edition and build before restoring an individual setting. Avoid applying a blanket list of defaults.

[Further reading · learn.microsoft.com](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/sc-query)
