---
title: Start a script at desktop sign-in
description: Place an XDG .desktop launcher under ~/.config/autostart/, distinguish graphical login from shell sessions, and verify a single launch.
guide: linux-login-autostart
sources: ["Setups/OS Environment/Linux/Troubleshooting and Tweak Guides for Linux (Debian Based)/How do you make a Bash script run automatically after login in Linux.txt"]
---

<ol class="visual-path">
  <li><strong>Test manually</strong><span>Run your script directly as your normal desktop user and confirm it exits cleanly without sudo prompts.</span></li>
  <li><strong>Create launcher</strong><span>Save a <code>.desktop</code> entry in <code>~/.config/autostart/</code> using absolute paths for both shell and script.</span></li>
  <li><strong>Verify sign-in</strong><span>Log out of the desktop session, sign back in, and check your log marker to confirm one execution.</span></li>
</ol>

<p class="checkpoint"><strong>Check</strong> No output after sign-in → verify absolute paths and <code>chmod +x</code> on the script. Ran twice → inspect <strong>Startup Applications</strong> for a duplicate entry.</p>

## Graphical desktop login vs. shell session

Choose the right autostart hook for the environment where your script needs to run:

<div class="compare-grid">
  <div class="compare-card">
    <span class="status-tag">Graphical login (XDG)</span>
    <h4><code>~/.config/autostart/*.desktop</code></h4>
    <p>Runs once when you sign into a graphical desktop environment (GNOME, KDE Plasma, XFCE, Cinnamon). Ideal for GUI apps or background desktop helpers.</p>
  </div>
  <div class="compare-card">
    <span class="status-tag">Login / interactive shell</span>
    <h4><code>~/.profile</code> or <code>~/.bashrc</code></h4>
    <p><code>~/.profile</code> runs for SSH and TTY login shells; <code>~/.bashrc</code> runs for every new interactive Bash terminal window. Do not place GUI launchers in <code>~/.bashrc</code> or they will respawn on every terminal tab.</p>
  </div>
</div>

## Desktop file location and minimal example

First create the directory if it does not exist (`mkdir -p ~/.config/autostart`), make your script executable (`chmod +x /home/example/scripts/my-task.sh`), and save `~/.config/autostart/my-task.desktop` with your own absolute path:

```ini
[Desktop Entry]
Type=Application
Name=My login task
Exec=/bin/bash /home/example/scripts/my-task.sh
X-GNOME-Autostart-enabled=true
```

## Example successful login verification

Adding a timestamp line inside your test script (`date '+%F %T desktop-login-ok' >> "$HOME/.local/state/my-task.log"`) makes it easy to prove the entry fired cleanly after signing out and back in:

<div class="terminal-sample">
  <div class="terminal-sample-head">
    <span>Verifying one clean launch after graphical sign-in</span>
    <small>Sample check</small>
  </div>
  <pre>$ ls -la ~/.config/autostart/my-task.desktop
-rw-r--r-- 1 example example 118 Dec 25 09:10 /home/example/.config/autostart/my-task.desktop

$ cat ~/.local/state/my-task.log
2026-12-25 09:14:02 desktop-login-ok</pre>
  <p class="terminal-sample-note">To disable the launcher later without deleting it, move the file out of <code>~/.config/autostart/</code> or append <code>Hidden=true</code> to the entry.</p>
</div>

## Official reference

- [XDG Desktop Application Autostart Specification (freedesktop.org)](https://specifications.freedesktop.org/autostart/latest/)
