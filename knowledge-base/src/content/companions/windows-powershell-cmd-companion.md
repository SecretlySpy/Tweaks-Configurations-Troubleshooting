---
title: PowerShell and Command Prompt side by side
description: Separates PowerShell and Command Prompt syntax into dedicated columns, preserves the original three-table boundaries, and illustrates safe read-only sample outputs.
guide: windows-powershell-cmd
sources:
  - Setups/OS Environment/Windows/Troubleshooting and Tweak Guides for Windows/Powershell and CMD Commands.docx
keywords: [PowerShell, Command Prompt, Get-Help, Get-ChildItem, Set-Location, net user, -Force, -Full, aliases]
platforms: [windows]
category: application-setup
---

<ol class="visual-path">
  <li><strong>Check your shell</strong><span>Confirm whether your prompt is PowerShell (<code>PS C:\&gt;</code>) or Command Prompt (<code>C:\&gt;</code>) before copying flags.</span></li>
  <li><strong>Inspect syntax first</strong><span>Run <code>Get-Help</code> in PowerShell or <code>help</code> / <code>/?</code> in Command Prompt before modifying accounts or files.</span></li>
  <li><strong>Test read-only</strong><span>Try a directory listing or location query and confirm the expected output path before any write command.</span></li>
</ol>

<p class="checkpoint"><strong>Check</strong> Unrecognized switch error → confirm which shell you opened and copy from that shell’s dedicated column in Table 1 below.</p>

### Table 1 · Commands by shell

The first table preserves the Word document’s exact six-command order while separating **PowerShell** and **Command Prompt** syntax into distinct columns:

| Commands | PowerShell | Command Prompt (`cmd.exe`) |
| --- | --- | --- |
| `get-help` | `Get-Help Get-ChildItem -Full` | `help dir` or `dir /?` |
| `ls` | `Get-ChildItem -LiteralPath 'C:\Program Files\Intel' -Force` | `dir /a "C:\Program Files\Intel"` |
| `pwd` | `Get-Location` | `cd` *(with no arguments)* |
| `cd` | `Set-Location 'D:\Folder'` or `Set-Location ..` | `cd /d "D:\Folder"` or `cd ..` |
| `net user … /add` | `net user ExampleUser * /add` *(elevated; prompts for password)* | `net user ExampleUser * /add` *(elevated; prompts for password)* |
| `net user … /delete` | `net user ExampleUser /delete` *(elevated; back up user files first)* | `net user ExampleUser /delete` *(elevated; back up user files first)* |

### Safe read-only sample outputs (PowerShell vs. Command Prompt)

<div class="compare-grid">
  <div class="compare-card">
    <span class="status-tag">PowerShell (PS C:\&gt;)</span>
    <h4>Read-only location, listing, and help</h4>
    <div class="terminal-sample">
      <div class="terminal-sample-head">
        <span>Sample PowerShell output</span>
        <small>Read-only</small>
      </div>
      <pre>PS C:\Users\Example&gt; Get-Location
Path
----
C:\Users\Example

PS C:\Users\Example&gt; Get-ChildItem -Force | Select-Object -First 3
Mode   LastWriteTime      Name
----   -------------      ----
d--h-- 2026-12-01 09:00   AppData
d----- 2026-12-20 14:15   Desktop
d----- 2026-12-22 10:30   Documents</pre>
    </div>
  </div>
  <div class="compare-card">
    <span class="status-tag">Command Prompt (C:\&gt;)</span>
    <h4>Equivalent read-only CMD commands</h4>
    <div class="terminal-sample">
      <div class="terminal-sample-head">
        <span>Sample Command Prompt output</span>
        <small>Read-only</small>
      </div>
      <pre>C:\Users\Example&gt; cd
C:\Users\Example

C:\Users\Example&gt; dir /a
12/01/2026  09:00 AM  &lt;DIR&gt;  AppData
12/20/2026  02:15 PM  &lt;DIR&gt;  Desktop
12/22/2026  10:30 AM  &lt;DIR&gt;  Documents

C:\Users\Example&gt; help dir
Displays a list of files and subdirectories in a directory.</pre>
    </div>
  </div>
</div>

### Table 2 · Parameter header

A dash marks a cell left blank in the original Word source.

<table aria-label="Parameter header in the Word source">
  <thead><tr><th scope="col">Parameter</th></tr></thead>
  <tbody><tr><td>—</td></tr></tbody>
</table>

### Table 3 · Parameter rows

<table aria-label="Parameter rows in the Word source">
  <tbody>
    <tr><th scope="row"><code>-force</code></th><td>—</td></tr>
    <tr><th scope="row"><code>-full</code></th><td>—</td></tr>
  </tbody>
</table>

In PowerShell, `-Force` on `Get-ChildItem` includes hidden and system items, and `-Full` on `Get-Help` shows complete syntax and examples. In Command Prompt, use slash-prefixed switches documented by `help` or `/?` (such as `dir /a` and `cd /d`).

On Windows Pro or higher, open **Computer Management → Local Users and Groups → Users**, open any newly created local account’s **Properties**, and enable **User must change password at next logon** when assigning a temporary password.

### Official references

- [`Get-Help` (Microsoft Learn)](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/get-help)
- [`Get-ChildItem` (Microsoft Learn)](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/get-childitem)
- [`Set-Location` (Microsoft Learn)](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/set-location)
- [`Get-Location` (Microsoft Learn)](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/get-location)
- [Command Prompt `dir` reference (Microsoft Learn)](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/dir)
- [Command Prompt `cd` reference (Microsoft Learn)](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/cd)
- [`net user` command reference (Microsoft Learn)](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/net-user)
