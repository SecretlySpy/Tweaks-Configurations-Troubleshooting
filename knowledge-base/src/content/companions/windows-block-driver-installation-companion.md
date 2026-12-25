---
title: Choose the driver policy and verify what it blocks
description: Match the policy to one device or a hardware model, plan for installed devices, and identify the original screenshots.
guide: windows-block-driver-installation
sources:
  - Setups/OS Environment/Windows/Troubleshooting and Tweak Guides for Windows/Stop Windows from installing drivers for specific devices.pdf
keywords: [Device Manager, Hardware IDs, Group Policy, gpedit.msc, Device Installation Restrictions, DenyDeviceIDs, driver block, captions]
platforms: [windows]
category: troubleshooting
---

<ol class="visual-path"><li>Select ID</li><li>Set policy</li><li>Verify scope</li></ol>


### Choose what Windows should match

Open the target device in **Device Manager → Properties → Details**. Choose the identifier that matches your intent.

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

<div class="notice notice--warning companion-callout">
  <p><strong>Retroactive blocking can make installed devices unusable.</strong> Leave <strong>Also apply to matching devices that are already installed</strong> cleared when you want the current device to keep working. If the change needs to apply to an installed device, test on nonessential hardware and confirm local recovery access first. A matching boot disk, keyboard, or network adapter can leave the PC inaccessible.</p>
</div>

<figure>
  <img class="guide-image--flip-y" src="/Tweaks-Configurations-Troubleshooting/assets/guides/windows-block-driver-installation/02-group-policy-device-installation-restrictions.png" width="400" height="455" loading="lazy" alt="Device Manager Details tab with Hardware Ids selected and multiple identifiers in the Value list" />
  <figcaption>In the original screenshot, the Property menu selects the ID type. Read the Value list from the top for the most specific hardware ID.</figcaption>
</figure>

### Apply, verify, and undo the policy

1. On Windows Pro, Enterprise, or Education, go to **Local Group Policy Editor → Computer Configuration → Administrative Templates → System → Device Installation → Device Installation Restrictions**. On an organization-managed PC, ask the administrator to make the change in the controlling policy.
2. Record the current policy entries and checkbox state. Open the policy you chose above, select **Enabled → Show**, and add the intended identifier.
3. Refresh computer policy with `gpupdate /target:computer /force` and verify the effective policy. Test the intended block with nonessential hardware. Confirm devices outside the intended scope still work.
4. To undo, remove the entries you added and restore the prior checkbox and policy state. Keep any pre-existing entries. Refresh policy again before retrying installation or updates.

### Identify the original screenshots

Use this map to match each original screenshot to the correct part of the procedure.

| Extracted figure | What the screenshot actually shows | Audit finding |
| --- | --- | --- |
| `01-device-manager-hardware-ids.png` | Device Manager → **Intel(R) HD Graphics 530 Properties** → **Driver** tab (provider, date, version, Roll Back / Disable / Uninstall buttons). | Use Figure 2 for the hardware ID picker. |
| `02-group-policy-device-installation-restrictions.png` | Device Manager → **Intel(R) HD Graphics 530 Properties** → **Details** tab with **Hardware Ids** selected (`PCI\VEN_8086&DEV_1912...`). | Use the **Property** dropdown to select an identifier. |
| `03-prevent-installation-policy.png` | Local Group Policy Editor (`gpedit.msc`) → **Device Installation Restrictions** highlighting **Prevent installation of devices that match any of these device IDs**. | Matches the policy list view. |
| `04-show-hardware-ids-dialog.png` | Policy properties window for **Prevent installation of devices that match any of these device IDs** (set to **Enabled** with the **Show…** button). | Shows the policy dialog where you click **Show…** to open the ID list. |
| `05-device-manager-blocked-status.png` | Repeat of Figure 3 (PDF pages 4 and 6). | Use the policy verification steps above. |
| `06-windows-unable-to-install-notification.png` | **gHacks.net** publisher logo. | Source attribution. |

### Official references

- [Device installation policies and the effect of retroactive blocking](https://learn.microsoft.com/en-us/windows/client-management/client-tools/manage-device-installation-with-group-policy#understanding-implications-of-applying-prevent-policies-retroactive)
- [Hardware IDs overview (Microsoft Learn)](https://learn.microsoft.com/en-us/windows-hardware/drivers/install/hardware-ids)
- [Group Policy refresh options](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/gpupdate)
