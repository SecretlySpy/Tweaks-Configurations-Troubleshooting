---
title: Check a Xiaomi device before changing packages
description: "Xiaomi Android Tweaks · android"
guide: android-xiaomi-tweaks
sources: ["Setups/OS Environment/Android/Tweaks for Android/Xiaomi.txt"]
---

<ol class="visual-path"><li>Connect</li><li>Confirm identity</li><li>Review package</li></ol>

Use a trusted computer and a data cable. Run adb devices and match the serial to the intended phone. If the status is unauthorized, unlock the phone and check the computer fingerprint before approving it.

Once the status reads device, use adb shell pm list packages only with the intended device connected. Compare names with your installed build. MIUI and HyperOS packages vary. Keep system, launcher and connectivity components in place. Prefer reversible changes in Settings → Apps.

[Further reading · developer.android.com](https://developer.android.com/tools/adb)
