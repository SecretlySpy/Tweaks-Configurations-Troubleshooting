---
title: Terminal shortcuts and file commands
description: Find command history, page through output, and copy or inspect files in the correct shell.
sources:
  - CLI
keywords: [terminal, history, Readline, PSReadLine, Get-Content, Copy-Item, shortcuts]
platforms: [windows, linux]
category: application-setup
---

<ol class="visual-path"><li>Choose shell</li><li>Find command</li><li>Check arguments</li></ol>


## History and paging

In Bash with Readline, or PowerShell with the default Windows-mode PSReadLine bindings, press **Ctrl+R** to search command history and **Tab** to complete a command or path. Key bindings can differ when you change the shell or editing mode. In an interactive pager such as `more`, **Enter** advances one line, **Space** advances a page, and **Q** exits.

[GNU Bash Readline interaction](https://www.gnu.org/software/bash/manual/html_node/Readline-Interaction.html) · [Microsoft PSReadLine functions](https://learn.microsoft.com/en-us/powershell/module/psreadline/about/about_psreadline_functions)

## File commands by shell

| Task | PowerShell | Bash |
| --- | --- | --- |
| List the current folder | `Get-ChildItem` | `ls` |
| Change folders | `Set-Location 'My folder'` | `cd 'My folder'` |
| Make a directory | `New-Item -ItemType Directory -Path 'My folder'` | `mkdir 'My folder'` |
| Rename a file | `Rename-Item -LiteralPath 'old.txt' -NewName 'new.txt'` | `mv old.txt new.txt` |
| Read a file | `Get-Content -LiteralPath 'notes.txt'` | `cat notes.txt` |
| Read the first five lines | `Get-Content -LiteralPath 'notes.txt' -TotalCount 5` | `head -n 5 notes.txt` |
| Read the last five lines | `Get-Content -LiteralPath 'notes.txt' -Tail 5` | `tail -n 5 notes.txt` |

The original mixes Unix commands with PowerShell options. In PowerShell, `cp`, `mv`, `rm`, and `cat` may resolve to cmdlets with different options. `Get-Command cp` shows what your current shell will run. The original also lists `mkdr` once. Use `mkdir` or the explicit PowerShell command in the table.

## Copy selected files in PowerShell

Run these examples from the directory that contains your files. Create or double-check the destination first.

```powershell
Copy-Item -Path '.\*.png' -Destination '.\images'
Copy-Item -LiteralPath '.\docs' -Destination '.\backup' -Recurse
```

Use `Get-ChildItem -Path '.\*.png'` before changing the copy command to a move or delete. The source's deletion example uses `-Force`, which can handle attributes such as hidden or read-only. It does not override filesystem permissions.

[Microsoft file and folder examples](https://learn.microsoft.com/en-us/powershell/scripting/samples/working-with-files-and-folders) · [Get-Content](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/get-content) · [Remove-Item](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/remove-item)
