---
title: Terminal shortcuts and file commands
description: Find command history, page through output, and copy or inspect files in the correct shell.
sources:
  - CLI
keywords: [terminal, history, Readline, PSReadLine, Get-Content, Copy-Item, shortcuts]
platforms: [windows, linux]
category: application-setup
---

<ol class="visual-path">
  <li><strong>Identify shell</strong><span>Confirm whether your prompt is PowerShell or Bash before choosing a command column.</span></li>
  <li><strong>Preview matches</strong><span>List matching files with <code>Get-ChildItem</code> or <code>ls</code> and verify the destination directory exists.</span></li>
  <li><strong>Verify result</strong><span>Compare destination filenames and counts before moving or deleting source files.</span></li>
</ol>

<p class="checkpoint"><strong>Check</strong> If copying a folder creates <code>backup/docs/docs/</code>, check whether the destination directory already existed before running <code>-Recurse</code>.</p>

## History and paging

In Bash (Readline) or PowerShell (default Windows-mode PSReadLine), press **Ctrl+R** to search command history interactively and **Tab** to complete commands or file paths. Key bindings vary if you switch editing modes (such as Vi mode). Inside a pager such as `more`, **Enter** advances one line, **Space** advances one page, and **Q** exits.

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

The original `CLI` cheat sheet mixes Unix aliases with PowerShell flags. On Windows PowerShell, `cp`, `mv`, `rm`, and `cat` resolve to PowerShell cmdlets that reject GNU flags—run `Get-Command cp` to see what your current shell executes. The original also typos `mkdr` once; use `mkdir` or `New-Item -ItemType Directory`.

## Before and after copying files

<div class="compare-grid">
  <div class="compare-card">
    <span class="status-tag">Before copying</span>
    <h4>Source folder + empty destination</h4>
    <pre>project/
├── chart.png
├── banner.png
└── images/        (empty)</pre>
  </div>
  <div class="compare-card">
    <span class="status-tag">After Copy-Item</span>
    <h4>Originals preserved, PNGs copied</h4>
    <pre>project/
├── chart.png
├── banner.png
└── images/
    ├── chart.png
    └── banner.png</pre>
  </div>
</div>

## Copy selected files in PowerShell

Run these commands from the folder containing your source files, after confirming the destination exists:

```powershell
Get-ChildItem -Path '.\*.png'
Copy-Item -Path '.\*.png' -Destination '.\images'
```

For recursive directory copies:

```powershell
Copy-Item -LiteralPath '.\docs' -Destination '.\backup' -Recurse
```

Preview with `Get-ChildItem` before changing a copy command into a move or delete. The source file’s delete example includes `-Force`, which overrides hidden or read-only attributes but does not bypass filesystem permissions.

## Official references

- [Debian `bash(1)` manual — Readline command-line editing](https://manpages.debian.org/bookworm/bash/bash.1.en.html)
- [Microsoft PSReadLine functions](https://learn.microsoft.com/en-us/powershell/module/psreadline/about/about_psreadline_functions)
- [Working with files and folders in PowerShell (Microsoft Learn)](https://learn.microsoft.com/en-us/powershell/scripting/samples/working-with-files-and-folders)
- [`Get-Content` reference (Microsoft Learn)](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/get-content)
- [`Remove-Item` reference (Microsoft Learn)](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/remove-item)
