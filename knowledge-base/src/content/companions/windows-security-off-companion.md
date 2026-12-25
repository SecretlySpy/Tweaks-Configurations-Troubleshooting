---
title: Investigate a blocked app safely
description: "Windows Security-Off Bundle · windows"
guide: windows-security-off
sources: ["Setups/OS Environment/Windows/Tweaks for Windows/Security Off.bat","Setups/OS Environment/Windows/Tweaks for Windows/Disable Windows Security.reg","Setups/OS Environment/Windows/Tweaks for Windows/Easy Access.bat"]
---

<ol class="visual-path"><li>Find event</li><li>Check publisher</li><li>Resolve detection</li></ol>

Start with Windows Security → Protection history. Expand the matching event and compare its timestamp and file path with the app you tried to open.

Keep protection enabled. For an unexpected detection, obtain a fresh copy from the publisher and ask the publisher or administrator to investigate. Keep unknown files quarantined. The archived disablement bundle affects unrelated apps too.

[Further reading · support.microsoft.com](https://support.microsoft.com/en-us/windows/security/windows-security/protection-history-in-the-windows-security-app)
