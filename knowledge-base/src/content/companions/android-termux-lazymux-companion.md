---
title: Check Termux before using older installation notes
description: "Lazymux in Termux · android"
guide: android-termux-lazymux
sources: ["Setups/OS Environment/Android/Packages and Tools in Termux/Lazymux in Termux.txt"]
---

<ol class="visual-path"><li>Identify build</li><li>Check add-ons</li><li>Review dependencies</li></ol>

Open Termux and run termux-info. Record the app version and package sources. Compare the app and plug-ins with the distribution listed in the installation guide.

Mixing plug-ins from different signing sources can cause installation failures. Back up your home directory before switching distributions. Treat the archived Lazymux installer as unverified and check each dependency against its maintainer’s documentation.

[Further reading · github.com](https://github.com/termux/termux-app#installation)
