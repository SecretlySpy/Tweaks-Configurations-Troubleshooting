---
title: PowerShell and Command Prompt side by side
description: Browse the original three-table layout with shell-specific examples and explanations for the blank parameter entries.
guide: windows-powershell-cmd
sources:
  - Setups/OS Environment/Windows/Troubleshooting and Tweak Guides for Windows/Powershell and CMD Commands.docx
keywords: [PowerShell, Command Prompt, Get-Help, Get-ChildItem, Set-Location, net user, -Force, -Full, aliases]
platforms: [windows]
category: application-setup
---

<ol class="visual-path"><li>Choose shell</li><li>Read syntax</li><li>Check parameters</li></ol>


### Table 1 · Commands

The first table follows the Word document’s command order. Use the example for your shell.

| Commands | Description |
| --- | --- |
| `get-help` | **PowerShell.** `Get-Help Get-ChildItem -Full` shows syntax, parameters, and examples. Use `help dir` for the Command Prompt equivalent of opening command help. |
| `ls` | **PowerShell.** `Get-ChildItem -LiteralPath 'C:\Program Files\Intel' -Force` includes hidden and system items if that folder exists. **Command Prompt.** `dir /a "C:\Program Files\Intel"`. |
| `pwd` | **PowerShell.** `Get-Location` displays the current directory. **Command Prompt.** Use `cd` without arguments. |
| `cd` | **PowerShell.** `Set-Location 'D:\Folder'`. **Command Prompt.** `cd /d "D:\Folder"` changes the drive and directory. Both shells support `cd ..` to go up one level. |
| `net user … /add` | **Elevated PowerShell or Command Prompt.** `net user ExampleUser * /add` prompts for a password and creates a local account. Replace `ExampleUser` with the intended name. |
| `net user … /delete` | **Elevated PowerShell or Command Prompt.** `net user ExampleUser /delete` removes the specified local account. Verify the name and back up its files before removal. |

### Table 2 · Parameter header

A dash marks a cell left blank in the Word source.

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

In PowerShell, `-Force` on `Get-ChildItem` includes hidden and system items. `-Full` on `Get-Help` displays detailed help. For Command Prompt, use the switches documented by `help` or the command’s `/?` option.

On Windows Pro or higher, open **Computer Management → Local Users and Groups → Users**. Open the new account’s **Properties** and select **User must change password at next logon** if a temporary password was assigned.

### Official references

- [Get-Help (Microsoft Learn)](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/get-help)
- [Get-ChildItem (Microsoft Learn)](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/get-childitem)
- [Set-Location (Microsoft Learn)](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/set-location)
- [Get-Location (Microsoft Learn)](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/get-location)
- [Command Prompt directory listing](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/dir)
- [Command Prompt directory changes](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/cd)
- [Net user command reference](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/net-user)
