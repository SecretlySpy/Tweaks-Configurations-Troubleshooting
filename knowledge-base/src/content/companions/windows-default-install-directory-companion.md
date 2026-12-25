---
title: Choose an installation drive safely without editing ProgramFilesDir
description: Use per-app installer paths, WinGet --location, and Windows Storage settings instead of editing the global ProgramFilesDir registry value.
guide: windows-default-install-directory
sources: ["Setups/OS Environment/Android/Packages and Tools in Termux/How to change Default Installation Directory.txt"]
---

<ol class="visual-path">
  <li><strong>Use app-level options</strong><span>Choose <strong>Custom</strong> or <strong>Advanced</strong> in an installer, or pass <code>--location</code> in WinGet when supported.</span></li>
  <li><strong>Pick a permanent drive</strong><span>Select a dedicated folder on an internal or always-mounted drive—never a removable USB stick.</span></li>
  <li><strong>Test launch &amp; updates</strong><span>Open the installed app from Start and test its built-in updater before removing older copies.</span></li>
</ol>

<p class="checkpoint"><strong>Check</strong> If a desktop installer offers no custom folder or rejects <code>--location</code>, accept its vendor default instead of redirecting Windows’ global <code>ProgramFilesDir</code> registry value.</p>

## Supported per-app options vs. archived registry tweak

Prefer supported per-app installation controls before looking at the archived registry steps below:

<div class="compare-grid">
  <div class="compare-card">
    <span class="status-tag">Recommended</span>
    <h4>Per-app installer, WinGet, or Windows Storage</h4>
    <p><strong>Desktop setup wizards:</strong> Choose <em>Custom</em> or <em>Advanced</em> and pick a folder such as <code>D:\Apps\AppName</code>.</p>
    <p><strong>WinGet CLI:</strong> Pass <code>--location</code> for installers that honor custom install directories.</p>
    <p><strong>Microsoft Store apps:</strong> Use <strong>Settings → System → Storage → Advanced storage settings → Where new content is saved</strong>.</p>
  </div>
  <div class="compare-card">
    <span class="status-tag">Archived · High risk</span>
    <h4>Global <code>ProgramFilesDir</code> registry edit</h4>
    <p>Changing <code>HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\ProgramFilesDir</code> redirects system-wide assumptions and is not supported by Microsoft for modern Windows. It can break Windows updates, Microsoft Store apps, and hardcoded uninstallers.</p>
  </div>
</div>

## WinGet custom-location example

Check whether an installer accepts a custom path, then supply `--location` with an explicit folder:

```powershell
winget show <Package.Id>
winget install --id <Package.Id> --location "D:\Apps\<AppFolder>"
```

If an installer ignores `--location`, it hardcodes its target path by design—leave it on `C:` and move large media libraries, game libraries (Steam/Epic/Xbox), or WSL virtual disks to your secondary drive instead.

## Official references

- [`winget install` options including `--location` (Microsoft Learn)](https://learn.microsoft.com/en-us/windows/package-manager/winget/install)
- [Free up drive space and manage storage locations in Windows (Microsoft Support)](https://support.microsoft.com/en-us/windows/experience/storage-filemanagement/free-up-drive-space-in-windows)
