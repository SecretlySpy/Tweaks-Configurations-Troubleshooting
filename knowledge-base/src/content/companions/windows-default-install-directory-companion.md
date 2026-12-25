---
title: Choose an installation drive
description: "Change the Default Installation Directory · windows"
guide: windows-default-install-directory
sources: ["Setups/OS Environment/Android/Packages and Tools in Termux/How to change Default Installation Directory.txt"]
---

<ol class="visual-path"><li>Check installer options</li><li>Pick a folder</li><li>Verify the app</li></ol>

The old ProgramFilesDir recipe changes a Windows-wide setting. For one desktop app, choose Custom or Advanced during setup and select a folder on the destination drive.

If you use WinGet, check the installer’s support for --location. When setup offers no location choice, use the default. Launch the app and check its update function before reclaiming space on the old drive.

[Further reading · learn.microsoft.com](https://learn.microsoft.com/en-us/windows/package-manager/winget/install)
