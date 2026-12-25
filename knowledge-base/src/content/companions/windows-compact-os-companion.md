---
title: Check Compact OS before changing compression
description: "Compact and Uncompact Windows · windows"
guide: windows-compact-os
sources: ["Setups/OS Environment/Windows/Tweaks for Windows/Compact Windows.bat","Setups/OS Environment/Windows/Tweaks for Windows/Uncompact Windows.bat"]
---

<ol class="visual-path"><li>Measure space</li><li>Query status</li><li>Compare savings</li></ol>

Record free space under Settings → System → Storage. In an elevated Command Prompt, use the query below to see whether Windows already compresses its system binaries.

~~~cmd
compact.exe /CompactOS:query
~~~

If compression is already active, repeating the operation offers no additional savings. Before reversing compression, ensure free space for expanded files. After any change, repeat the query and compare free space on the same drive.

[Further reading · learn.microsoft.com](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/compact)
