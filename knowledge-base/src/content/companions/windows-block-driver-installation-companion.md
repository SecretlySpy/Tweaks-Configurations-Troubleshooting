---
title: Verified figure map, Windows edition boundaries, and rollback steps
description: Reconciles the six extracted PDF screenshots against their actual contents and adds Group Policy verification and unblock steps.
guide: windows-block-driver-installation
sources:
  - Setups/OS Environment/Windows/Troubleshooting and Tweak Guides for Windows/Stop Windows from installing drivers for specific devices.pdf
keywords: [Device Manager, Hardware IDs, Group Policy, gpedit.msc, Device Installation Restrictions, DenyDeviceIDs, driver block, captions]
platforms: [windows]
category: troubleshooting
---

## Verified figure-to-screenshot map

The existing figure captions above are preserved verbatim from the migration pipeline, but direct pixel inspection of the 12-page PDF confirmed caption mismatches and a duplicate image in the source capture. Use this map when matching the screenshots to each step:

| Extracted figure | What the screenshot actually shows | Audit finding |
| --- | --- | --- |
| `01-device-manager-hardware-ids.png` | Device Manager → **Intel(R) HD Graphics 530 Properties** → **Driver** tab (provider, date, version, Roll Back / Disable / Uninstall buttons). | Shows the **Driver** tab rather than the **Details → Hardware Ids** tab named in the original caption. |
| `02-group-policy-device-installation-restrictions.png` | Device Manager → **Intel(R) HD Graphics 530 Properties** → **Details** tab with **Hardware Ids** selected (`PCI\VEN_8086&DEV_1912...`). | Shows **Hardware Ids** in Device Manager, not the Group Policy Editor. |
| `03-prevent-installation-policy.png` | Local Group Policy Editor (`gpedit.msc`) → **Device Installation Restrictions** highlighting **Prevent installation of devices that match any of these device IDs**. | Matches the policy list view. |
| `04-show-hardware-ids-dialog.png` | Policy properties window for **Prevent installation of devices that match any of these device IDs** (set to **Enabled** with the **Show…** button). | Shows the policy dialog where you click **Show…** to open the ID list. |
| `05-device-manager-blocked-status.png` | Byte-identical repeat of Figure 3 (`Device Installation Restrictions` in `gpedit.msc`, repeated on PDF pages 4 and 6). | Does **not** show a Device Manager blocked-status dialog; the repeated artwork comes from the source PDF. |
| `06-windows-unable-to-install-notification.png` | **gHacks.net** site logo from the captured web article print-out. | Publisher logo, not a Windows taskbar driver-block notification. |

## Complete procedure, edition limits, and rollback

1. **Collect all relevant Hardware IDs.** Open **Device Manager** (`devmgmt.msc`), open the device’s **Properties → Details → Hardware Ids**, and copy every listed ID (starting with the most specific `PCI\VEN_...` or `USB\VID_...` value).
2. **Apply the policy (Windows Pro, Enterprise, and Education).** Open `gpedit.msc` → **Computer Configuration → Administrative Templates → System → Device Installation → Device Installation Restrictions** → **Prevent installation of devices that match any of these device IDs** → **Enabled** → **Show…** → paste each Hardware ID → **OK**.
   - **Conflict / edition note:** Windows Home does not ship `gpedit.msc`. The source PDF links a third-party `gpedit` workaround; official Microsoft Group Policy management for device installation targets Pro, Enterprise, and Education editions (where the policy writes to `HKLM\SOFTWARE\Policies\Microsoft\Windows\DeviceInstall\Restrictions\DenyDeviceIDs`).
3. **Refresh policy and verify.** Run `gpupdate /force` from an elevated prompt. Optional: enable **Also apply to matching devices that are already installed** only if you intentionally want Windows to block updates for the currently installed instance.
4. **How to unblock a device later.** Return to **Prevent installation of devices that match any of these device IDs**, remove the device’s Hardware IDs from **Show…** (or set the policy back to **Not Configured**), and run `gpupdate /force` before installing the new driver.

## Official references

- [Manage device installation with Group Policy (Microsoft Learn)](https://learn.microsoft.com/en-us/windows/client-management/client-tools/manage-device-installation-with-group-policy)
- [Hardware IDs overview (Microsoft Learn)](https://learn.microsoft.com/en-us/windows-hardware/drivers/install/hardware-ids)
