---
title: Diagnose a missing snapd socket
description: "Linux Troubleshooting · linux"
guide: linux-troubleshooting
sources: ["Setups/OS Environment/Linux/Troubleshooting and Tweak Guides for Linux (Debian Based)/Troubleshooting.txt"]
---

<ol class="visual-path"><li>Check package</li><li>Inspect socket</li><li>Test client</li></ol>

On Debian with systemd, check apt policy snapd. If Installed reads (none) and you need Snap, follow the Debian installation guide below.

Check systemctl status snapd.socket snapd.service. An active socket can start the service on demand. For a failed unit, inspect journalctl -u snapd.service -b before reinstalling. After setup, sign in again and check snap version for a server version.

[Further reading · snapcraft.io](https://snapcraft.io/docs/installing-snap-on-debian/)
