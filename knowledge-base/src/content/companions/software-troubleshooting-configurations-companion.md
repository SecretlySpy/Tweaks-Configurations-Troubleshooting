---
title: Restored 5-topic workflows, copyable snippets, and version notes
description: Splits the 5 developer tools into separate visual sequences, adds the Kivy examples prerequisite and missing-file check, and replaces broken legacy links.
guide: software-troubleshooting-configurations
sources:
  - Setups/Programming Related/Software Troubleshooting and Configurations.docx
  - Setups/Programming Related/Software Troubleshooting and Configurations.pdf
keywords: [Kivy, Android Studio, JVM, studio.vmoptions, gradle.properties, WSL2, WSLg, XFCE, Eclipse, eclipse.ini, -vm]
platforms: [windows, linux]
category: troubleshooting
---

<ol class="visual-path">
  <li><strong>Jump to your tool</strong><span>Use the 5 isolated tool sections below—a JVM launch crash and a Gradle build stall need different fixes.</span></li>
  <li><strong>Back up options</strong><span>Copy existing <code>.vmoptions</code>, <code>gradle.properties</code>, or <code>eclipse.ini</code> files before changing flags.</span></li>
  <li><strong>Verify one change</strong><span>Relaunch the tool and test a minimal project before stacking additional tuning tweaks.</span></li>
</ol>

<p class="checkpoint"><strong>Check</strong> If an IDE still fails to start after editing JVM options, restore your backed-up file and capture the exact startup error and runtime version.</p>

## Restored cross-references from the Word table of contents

The top of `Software Troubleshooting and Configurations.docx` links three sibling Windows guides:

- [Windows Troubleshooting and Tweak Guides](/Tweaks-Configurations-Troubleshooting/guides/windows/troubleshooting-and-tweaks/)
- [Windows Power Option Guides](/Tweaks-Configurations-Troubleshooting/guides/windows/power-option-guides/)
- [Stop Windows from Installing Drivers for Specific Devices](/Tweaks-Configurations-Troubleshooting/guides/windows/block-specific-driver-installation/)

## 1. Kivy GUI Framework (Python)

<ol class="trace-chain">
  <li><strong>1. Create &amp; activate venv</strong>Isolate Python packages before installing GUI wheels.<code>python -m venv kivy_venv</code></li>
  <li><strong>2. Install Kivy + examples</strong>Install both base Kivy and the separate <code>kivy_examples</code> package.<code>pip install "kivy[base]" kivy_examples</code></li>
  <li><strong>3. Launch showcase</strong>Run the demo from the activated environment (admin rights not needed in user folders).<code>showcase\main.py</code></li>
</ol>

```cmd
kivy_venv\Scripts\activate
python -m pip install "kivy[base]" kivy_examples
python kivy_venv\share\kivy-examples\demo\showcase\main.py
```

<div class="decision-grid">
  <div class="decision-card decision-card--warn">
    <span class="status-tag">Missing file branch</span>
    <h4><code>can't open file ... showcase\main.py</code></h4>
    <p>Confirm the same virtual environment is active and verify where <code>kivy_examples</code> installed its files:</p>
    <pre>python -m pip show kivy_examples</pre>
  </div>
  <div class="decision-card decision-card--info">
    <span class="status-tag">Updated source</span>
    <h4>LikeGeeks link returns HTTP 404</h4>
    <p>The archived LikeGeeks tutorial (<code>likegeeks.com/kivy-tutorial/</code>) is dead. Use the official <a href="https://kivy.org/doc/stable/gettingstarted/installation.html">Kivy installation documentation</a> for current Python wheel versions.</p>
  </div>
</div>

## 2. Failed to create JVM in Android Studio

<ol class="trace-chain">
  <li><strong>1. Check runtime</strong>Verify <code>JAVA_HOME</code> points to a valid JDK if you overrode Android Studio’s bundled JetBrains Runtime (<strong>JBR</strong>).</li>
  <li><strong>2. Locate user config</strong>Open <code>%APPDATA%\Google\&lt;AndroidStudioVersion&gt;\</code> (for example <code>AndroidStudio2024.x</code>).</li>
  <li><strong>3. Reset VM options</strong>Move or rename custom <code>studio64.exe.vmoptions</code> so Android Studio reverts to default JVM flags, then relaunch.</li>
</ol>

## 3. Performance tweaks for Android Studio &amp; Gradle

<ol class="trace-chain">
  <li><strong>1. Check available RAM</strong>Reserve memory for Windows and Android emulators before raising <code>-Xmx</code>.</li>
  <li><strong>2. Update VM &amp; Gradle files</strong>Apply clean flags via <em>Help → Edit Custom VM Options</em> and <code>gradle.properties</code>.</li>
  <li><strong>3. Toggle offline carefully</strong>Use <code>--offline</code> only when dependencies are cached; remove it whenever adding or upgrading libraries.</li>
</ol>

**Clean custom VM options (*Help → Edit Custom VM Options*):**

```text
-Xms1024m
-Xmx4096m
-XX:ReservedCodeCacheSize=440m
-XX:+UseCompressedOops
-XX:-HeapDumpOnOutOfMemoryError
-Dfile.encoding=UTF-8
```

<div class="notice notice--warning companion-callout">
  <p><strong>Version conflict removed:</strong> The original snippet includes <code>-XX:MaxPermSize=1024m</code> and an inline <code>#</code> comment on <code>-Xmx4096m</code>. PermGen was removed in Java 8, and modern Android Studio ships JBR 17/21 where removed flags or trailing inline comments prevent JVM startup (re-triggering Topic 2).</p>
</div>

**Gradle parallel build settings (`gradle.properties`):**

```properties
org.gradle.daemon=true
org.gradle.parallel=true
```

Under *Settings → Editor → File Types → Ignored Files and Folders*, you can ignore `Thumbs.db;`, and toggle *File → Power Save Mode* temporarily to pause background inspections while editing.

## 4. WSL 2 &amp; Ubuntu Linux GUI

<div class="compare-grid">
  <div class="compare-card">
    <span class="status-tag">Recommended (Current)</span>
    <h4>Built-in WSLg (Windows 11 &amp; updated Windows 10)</h4>
    <p>Current WSL 2 includes <strong>WSLg</strong> automatically—install a Linux GUI app inside Ubuntu and launch it directly with no third-party X server or XFCE setup.</p>
  </div>
  <div class="compare-card">
    <span class="status-tag">Archived alternative</span>
    <h4>External X server + XFCE desktop</h4>
    <p>The archived YouTube workflow configures a full XFCE desktop session over an external Windows X server. Use it only if you explicitly want a full windowed Linux desktop instead of native WSLg app windows.</p>
  </div>
</div>

## 5. Incompatible JVM for Eclipse IDE

<ol class="trace-chain">
  <li><strong>1. Check minimum JDK</strong>Recent Eclipse releases require <strong>Java 17 or Java 21</strong> (older examples used JDK 11).</li>
  <li><strong>2. Edit <code>eclipse.ini</code></strong>Place <code>-vm</code> and the full path to <code>javaw.exe</code> on two separate lines strictly <strong>above</strong> <code>-vmargs</code>.</li>
  <li><strong>3. Relaunch &amp; confirm</strong>Open <em>Help → About Eclipse IDE → Installation Details → Configuration</em> to confirm the active VM.</li>
</ol>

```ini
-vm
C:\Program Files\Java\jdk-17\bin\javaw.exe
-vmargs
```

Any `-vm` entry placed *after* `-vmargs` is silently ignored by the Eclipse launcher.

## Official references

- [Kivy installation documentation](https://kivy.org/doc/stable/gettingstarted/installation.html)
- [Configure Android Studio &amp; VM options (Android Developers)](https://developer.android.com/studio/intro/studio-config)
- [Gradle Build Environment (`gradle.properties`)](https://docs.gradle.org/current/userguide/build_environment.html)
- [Run Linux GUI apps on WSL with WSLg (Microsoft Learn)](https://learn.microsoft.com/en-us/windows/wsl/tutorials/gui-apps)
- [Running Eclipse and configuring `eclipse.ini` (Eclipse Help)](https://help.eclipse.org/latest/topic/org.eclipse.platform.doc.user/tasks/running_eclipse.htm)
