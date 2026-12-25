---
title: Install Wine from Debian packages
description: "Application Installation Commands · linux"
guide: linux-application-installation
sources: ["Setups/OS Environment/Linux/Troubleshooting and Tweak Guides for Linux (Debian Based)/Application Installation commands in Linux.txt"]
---

<ol class="visual-path"><li>Check release</li><li>Preview changes</li><li>Install and verify</li></ol>

Read /etc/os-release to identify the distribution. On Debian, refresh the package lists with sudo apt update, then check apt policy wine for a candidate from the expected archive.

Preview with apt -s install wine. If the proposed changes look right, run sudo apt install wine and verify with wine --version. If there is no candidate, check your release and repositories. Skip the legacy apt-key commands. [Debian key management](https://manpages.debian.org/bookworm/apt/apt-key.8.en.html)

[Further reading · www.debian.org](https://www.debian.org/doc/manuals/debian-faq/pkgtools.html)
