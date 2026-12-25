---
title: Original table structure, shell differences, and working syntax
description: Restores the three native tables from the Word document, resolves PowerShell versus Command Prompt conflicts, and verifies working command syntax.
guide: windows-powershell-cmd
sources:
  - Setups/OS Environment/Windows/Troubleshooting and Tweak Guides for Windows/Powershell and CMD Commands.docx
keywords: [PowerShell, Command Prompt, Get-Help, Get-ChildItem, Set-Location, net user, -Force, -Full, aliases]
platforms: [windows]
category: application-setup
---

## Native Word table structure

The original `.docx` file stores its entries across three native tables: one 7-row command table, a 2-row `Parameter` header table, and a 2-row parameter list (`-force`, `-full`) with blank description cells. The guide tables above regroup those entries and add descriptions; the verified original cells are summarized below with working shell forms alongside them.

| Original table & entry | Shell scope | Working command & note |
| --- | --- | --- |
| Table 1: `get-help` (`get-help ls`, `get-help cd`, `get-help ls -full`, `get-help cd -full`) | PowerShell only | `Get-Help Get-ChildItem -Full` — shows cmdlet syntax, parameters, and examples. Run `Update-Help` in an elevated PowerShell window if local help files are not downloaded yet. |
| Table 1: `ls` (`ls C:\`, `ls C:\(“Program Files”)\(Intel) -force`) | PowerShell alias (`Get-ChildItem`) | `Get-ChildItem -LiteralPath 'C:\Program Files\Intel' -Force` — **syntax conflict resolved:** the original example uses curly quotes and parentheses that fail in PowerShell. In Command Prompt (`cmd.exe`), use `dir /a "C:\Program Files\Intel"`. |
| Table 1: `pwd` | PowerShell alias (`Get-Location`) | `Get-Location` in PowerShell, or `cd` (with no arguments) in Command Prompt. |
| Table 1: `cd` (`cd C:\Users\Archim\Desktop`, `cd ..`, `Tab` auto-complete) | PowerShell (`Set-Location`) & Command Prompt | `Set-Location 'C:\Users\Archim\Desktop'` in PowerShell. In Command Prompt, add `/d` when changing drive letters (`cd /d D:\Folder`). |
| Table 1: `net user (username) (temporary password) /add /logonpasswordchg:yes` | Elevated PowerShell or Command Prompt | `net user <username> * /add /logonpasswordchg:yes` — using `*` prompts for the temporary password interactively so it is not recorded in shell history. |
| Table 1: `net user (username) /del` | Elevated PowerShell or Command Prompt | Removes the specified local account; verify account ownership and backups before deleting. |
| Tables 2–3: `Parameter` → `-force`, `-full` | PowerShell parameters | Both description cells are blank in the source `.docx`. `-Force` applies to file-system cmdlets such as `Get-ChildItem` (includes hidden and system items); `-Full` applies to `Get-Help`. Neither works as a Command Prompt switch. |

## Official references

- [Get-Help (Microsoft Learn)](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/get-help)
- [Get-ChildItem (Microsoft Learn)](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/get-childitem)
- [Set-Location (Microsoft Learn)](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/set-location)
- [Get-Location (Microsoft Learn)](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/get-location)
- [Net user command reference (Microsoft Learn)](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-server-2012-r2-and-2012/cc771865(v=ws.11))
