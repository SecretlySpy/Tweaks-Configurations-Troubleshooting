---
title: Choose the driver policy and verify what it blocks
description: Puts the retroactive blocking warning upfront, pairs upright original screenshots with corrected captions, and matches each identifier to the right Group Policy.
guide: windows-block-driver-installation
sources:
  - Setups/OS Environment/Windows/Troubleshooting and Tweak Guides for Windows/Stop Windows from installing drivers for specific devices.pdf
keywords: [Device Manager, Hardware IDs, Group Policy, gpedit.msc, Device Installation Restrictions, DenyDeviceIDs, driver block, captions]
platforms: [windows]
category: troubleshooting
---

<ol class="visual-path">
  <li><strong>Review warning first</strong><span>Decide whether already-installed devices must keep working before enabling any restriction policy.</span></li>
  <li><strong>Match ID to policy</strong><span>Copy either a Device instance path or narrow Hardware ID from Device Manager → Details.</span></li>
  <li><strong>Apply &amp; test scope</strong><span>Refresh computer policy with <code>gpupdate</code>, test with nonessential hardware, and verify unrelated devices work.</span></li>
</ol>

<p class="checkpoint"><strong>Check</strong> Unexpected block → remove only the entries you added, restore the previous checkbox state, and run <code>gpupdate /target:computer /force</code> from a local administrator session.</p>

<div class="notice notice--warning companion-callout">
  <p><strong>Read before enabling any policy: retroactive blocking can make installed devices unusable.</strong> Leave <strong>Also apply to matching devices that are already installed</strong> cleared whenever you want an existing device to keep working. If a block must apply retroactively, test on nonessential hardware and confirm local recovery access first—matching a boot disk, keyboard, or network adapter can lock you out of Windows.</p>
</div>

## Choose what Windows should match

Open the target device in **Device Manager → Properties → Details**. Pick the narrower identifier that fits your goal:

<dl class="companion-choices">
  <div>
    <dt>One device instance</dt>
    <dd>Copy <strong>Device instance path</strong>. Use <strong>Prevent installation of devices that match any of these device instance IDs</strong> to target that instance on this PC.</dd>
  </div>
  <div>
    <dt>Devices that share a hardware ID</dt>
    <dd>Choose <strong>Hardware Ids</strong>. Use the narrowest verified ID with <strong>Prevent installation of devices that match any of these device IDs</strong>. Broader entries can affect other devices or revisions.</dd>
  </div>
</dl>

## Original screenshots paired with corrected captions

The original PDF captions in *Restored document visuals and tables* below are preserved verbatim, but several screenshots do not match their archived captions (for instance, Figure 1 is the **Driver** tab while Figure 2 is the **Details / Hardware Ids** tab). Use these upright figures with verified captions:

<div class="figure-gallery">
  <div class="figure-card">
    <span class="figure-card-label">Step 1 · Figure 1 (Driver tab — inspect current driver)</span>
    <figure>
      <img class="guide-image--flip-y" src="/Tweaks-Configurations-Troubleshooting/assets/guides/windows-block-driver-installation/01-device-manager-hardware-ids.png" width="400" height="455" loading="lazy" alt="Device Manager Properties Driver tab showing provider, date, version, and Roll Back or Disable buttons" />
      <figcaption><strong>Corrected caption:</strong> Device Manager <strong>Driver</strong> tab showing driver provider, date, and version. Switch to the <strong>Details</strong> tab (Figure 2) to copy Hardware IDs.</figcaption>
    </figure>
  </div>

  <div class="figure-card">
    <span class="figure-card-label">Step 2 · Figure 2 (Details tab — copy Hardware Ids)</span>
    <figure>
      <img class="guide-image--flip-y" src="/Tweaks-Configurations-Troubleshooting/assets/guides/windows-block-driver-installation/02-group-policy-device-installation-restrictions.png" width="400" height="455" loading="lazy" alt="Device Manager Details tab with Hardware Ids selected in the Property menu and specific identifiers listed in Value" />
      <figcaption><strong>Corrected caption:</strong> Device Manager <strong>Details</strong> tab with <strong>Hardware Ids</strong> selected. Read the Value list from the top for the most specific ID.</figcaption>
    </figure>
  </div>

  <div class="figure-card">
    <span class="figure-card-label">Step 3 · Figure 3 (Group Policy — Device Installation Restrictions)</span>
    <figure>
      <img class="guide-image--flip-y" src="/Tweaks-Configurations-Troubleshooting/assets/guides/windows-block-driver-installation/03-prevent-installation-policy.png" width="823" height="530" loading="lazy" alt="Local Group Policy Editor showing Device Installation Restrictions highlighting Prevent installation of devices that match any of these device IDs" />
      <figcaption><strong>Corrected caption:</strong> Local Group Policy Editor (<code>gpedit.msc</code>) → <strong>Device Installation Restrictions</strong> highlighting <strong>Prevent installation of devices that match any of these device IDs</strong>.</figcaption>
    </figure>
  </div>

  <div class="figure-card">
    <span class="figure-card-label">Step 4 · Figure 4 (Policy properties — Enabled &amp; Show…)</span>
    <figure>
      <img class="guide-image--flip-y" src="/Tweaks-Configurations-Troubleshooting/assets/guides/windows-block-driver-installation/04-show-hardware-ids-dialog.png" width="686" height="636" loading="lazy" alt="Group Policy properties dialog set to Enabled with the Show button visible under Options and retroactive checkbox" />
      <figcaption><strong>Corrected caption:</strong> Policy properties window set to <strong>Enabled</strong>. Click <strong>Show…</strong> to add copied IDs, and keep the retroactive checkbox cleared unless explicitly tested.</figcaption>
    </figure>
  </div>
</div>

## Apply, verify, and undo the policy

1. On Windows Pro, Enterprise, or Education, open **Local Group Policy Editor (`gpedit.msc`) → Computer Configuration → Administrative Templates → System → Device Installation → Device Installation Restrictions**. On an organization-managed PC, coordinate through the controlling administrator policy.
2. Record existing entries and checkbox state first. Open the policy matching your ID type, select **Enabled → Show…**, and paste the exact identifier.
3. Apply and verify computer policy from an elevated terminal:

```cmd
gpupdate /target:computer /force
```

4. Test the block on nonessential hardware and confirm unrelated devices continue functioning normally.
5. **Rollback:** Remove only the entries you added, restore the previous checkbox and policy state, preserve pre-existing entries, and re-run `gpupdate /target:computer /force`.

## Complete original figure audit table

| Extracted figure | What the screenshot actually shows | Audit finding |
| --- | --- | --- |
| `01-device-manager-hardware-ids.png` | Device Manager → **Intel(R) HD Graphics 530 Properties** → **Driver** tab. | Use Figure 2 for the hardware ID picker. |
| `02-group-policy-device-installation-restrictions.png` | Device Manager → **Details** tab with **Hardware Ids** selected (`PCI\VEN_8086&DEV_1912...`). | Select the ID type from the **Property** menu. |
| `03-prevent-installation-policy.png` | Local Group Policy Editor → **Device Installation Restrictions** list view. | Matches the policy list view. |
| `04-show-hardware-ids-dialog.png` | Policy properties dialog (**Enabled**, **Show…**, retroactive checkbox). | Click **Show…** to open the ID list. |
| `05-device-manager-blocked-status.png` | Duplicate of Figure 3 from PDF pages 4 and 6. | Verify using `gpupdate` and Device Manager status. |
| `06-windows-unable-to-install-notification.png` | **gHacks.net** publisher logo. | Source attribution banner only. |

## Official references

- [Device installation policies and the effect of retroactive blocking (Microsoft Learn)](https://learn.microsoft.com/en-us/windows/client-management/client-tools/manage-device-installation-with-group-policy#understanding-implications-of-applying-prevent-policies-retroactive)
- [Hardware IDs overview (Microsoft Learn)](https://learn.microsoft.com/en-us/windows-hardware/drivers/install/hardware-ids)
- [Group Policy refresh options (`gpupdate`) (Microsoft Learn)](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/gpupdate)
