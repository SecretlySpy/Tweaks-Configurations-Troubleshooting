---
title: Restored 5-topic structure, copyable snippets, and version notes
description: Restores the numbered Word headings, internal Windows cross-references, and code blocks lost in plain extraction, and updates legacy Java/WSL notes.
guide: software-troubleshooting-configurations
sources:
  - Setups/Programming Related/Software Troubleshooting and Configurations.docx
  - Setups/Programming Related/Software Troubleshooting and Configurations.pdf
keywords: [Kivy, Android Studio, JVM, studio.vmoptions, gradle.properties, WSL2, WSLg, XFCE, Eclipse, eclipse.ini, -vm]
platforms: [windows, linux]
category: troubleshooting
---

<ol class="visual-path"><li>Identify tool</li><li>Match runtime</li><li>Test startup</li></ol>


## Restored cross-references from the Word table of contents

The top of `Software Troubleshooting and Configurations.docx` links three Windows reference guides stored in the sibling folder:

- [Windows Troubleshooting and Tweak Guides](/Tweaks-Configurations-Troubleshooting/guides/windows/troubleshooting-and-tweaks/)
- [Windows Power Option Guides](/Tweaks-Configurations-Troubleshooting/guides/windows/power-option-guides/)
- [Stop Windows from Installing Drivers for Specific Devices](/Tweaks-Configurations-Troubleshooting/guides/windows/block-specific-driver-installation/)

## 1. Kivy GUI Framework (Python)

After installing Kivy inside a virtual environment (`kivy_venv`), activate it and launch the showcase demo from Command Prompt (administrator rights are only needed if the virtual environment lives in a protected system directory):

```cmd
kivy_venv\Scripts\activate
python kivy_venv\share\kivy-examples\demo\showcase\main.py
```

- **Link status:** The original LikeGeeks desktop tutorial (`https://likegeeks.com/kivy-tutorial/`) returned **HTTP 404** during the repository audit and no official replacement exists on that host. Use the official [Kivy installation documentation](https://kivy.org/doc/stable/gettingstarted/installation.html) for current Python wheel and dependency setup.

## 2. Failed to create JVM in Android Studio

1. Verify that your JDK environment variable (`JAVA_HOME`) points to a valid JDK if you are not using Android Studio’s bundled JetBrains Runtime (JBR).
2. Open `%APPDATA%\Google\<AndroidStudioVersion>\` (for example `C:\Users\%USERNAME%\AppData\Roaming\Google\AndroidStudio2024.x\`).
3. Move or delete the custom `studio64.exe.vmoptions` file so Android Studio falls back to its default JVM configuration, then relaunch.

## 3. Performance tweaks for Android Studio & Gradle

- **Compiler offline mode:** *Settings → Build, Execution, Deployment → Compiler* → enable **Compile independent modules in parallel** and add `--offline` only when your dependencies are already cached locally (remove `--offline` whenever you add or upgrade libraries).
- **Custom VM options (*Help → Edit Custom VM Options*):**
  ```text
  -Xms1024m
  -Xmx4096m
  -XX:ReservedCodeCacheSize=440m
  -XX:+UseCompressedOops
  -XX:-HeapDumpOnOutOfMemoryError
  -Dfile.encoding=UTF-8
  ```
  **Version conflict note:** The original snippet includes `-XX:MaxPermSize=1024m` and an inline `#` comment on `-Xmx4096m`. PermGen (`MaxPermSize`) was removed in Java 8 and modern Android Studio ships JBR 17/21, where unrecognized flags or trailing comments on an option line can prevent the IDE from starting (re-triggering Topic 2’s *"Failed to create JVM"* error). Leave enough RAM free for the OS and emulator rather than allocating most of system memory.
- **Gradle settings (`gradle.properties`):**
  ```properties
  org.gradle.daemon=true
  org.gradle.parallel=true
  ```
- **Editor exclusions:** Under *Settings → Editor → File Types → Ignored Files and Folders*, add `Thumbs.db;` (and use *File → Power Save Mode* temporarily when editing without background inspections).

## 4. WSL 2 & Ubuntu Linux GUI

- **Modern approach (Windows 11 and updated Windows 10):** Current WSL 2 includes **WSLg** out of the box, which runs Linux GUI apps directly without configuring an external Windows X server or XFCE desktop.
- **Legacy approach:** The source links a YouTube tutorial for installing an XFCE desktop session over WSL 2; treat that workflow as optional if you specifically want a full windowed desktop environment instead of native WSLg app windows.

## 5. Incompatible JVM for Eclipse IDE

In `eclipse.ini` (inside your Eclipse installation folder), place `-vm` and the path to `javaw.exe` on **two separate lines immediately above `-vmargs`**:

```ini
-vm
C:\Program Files\Java\jdk-17\bin\javaw.exe
-vmargs
```

**Version note:** The original example uses `jdk-11.0.9`. Check your Eclipse release’s minimum Java requirement—recent Eclipse IDE releases require **Java 17 or Java 21** (and any `-vm` entry placed *after* `-vmargs` is ignored by the launcher).

## Official references

- [Kivy installation documentation](https://kivy.org/doc/stable/gettingstarted/installation.html)
- [Configure Android Studio & VM options (Android Developers)](https://developer.android.com/studio/intro/studio-config)
- [Gradle Build Environment (`gradle.properties`)](https://docs.gradle.org/current/userguide/build_environment.html)
- [Run Linux GUI apps on WSL with WSLg (Microsoft Learn)](https://learn.microsoft.com/en-us/windows/wsl/tutorials/gui-apps)
- [Running Eclipse and configuring `eclipse.ini` (Eclipse Help)](https://help.eclipse.org/latest/topic/org.eclipse.platform.doc.user/tasks/running_eclipse.htm)
