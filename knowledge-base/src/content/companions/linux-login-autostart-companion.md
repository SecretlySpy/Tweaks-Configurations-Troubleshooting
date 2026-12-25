---
title: Start a script at desktop sign-in
description: "Run a Bash Script After Login · linux"
guide: linux-login-autostart
sources: ["Setups/OS Environment/Linux/Troubleshooting and Tweak Guides for Linux (Debian Based)/How do you make a Bash script run automatically after login in Linux.txt"]
---

<ol class="visual-path"><li>Test manually</li><li>Add launcher</li><li>Sign in again</li></ol>

For an XDG desktop, test your own script as your normal user. Create ~/.config/autostart/my-task.desktop and replace the example path below with the full path to your script.

~~~ini
[Desktop Entry]
Type=Application
Name=My login task
Exec=/bin/bash /home/example/scripts/my-task.sh
~~~

Sign out and back in. Check the expected output once. If it runs twice, check the desktop’s Startup Applications list for another launcher. To disable this entry, move the file outside autostart. This applies to graphical sessions.

[Further reading · specifications.freedesktop.org](https://specifications.freedesktop.org/autostart/latest/)
