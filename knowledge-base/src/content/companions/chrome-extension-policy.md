---
title: Require an extension on managed Chrome
description: Map the original Windows registry example to Chrome’s documented force-install policy and verify the result.
sources:
  - Setups/Softwares_Apps_Extensions Configurations/Enforce Extension on Google Chrome.txt
keywords: [Chrome, extension, Chrome Enterprise, ExtensionInstallForcelist, policy, registry]
platforms: [windows]
category: application-setup
---

<ol class="visual-path"><li>Check ownership</li><li>Apply policy</li><li>Verify in Chrome</li></ol>


Use this procedure on a Chrome installation you administer. Force-installed extensions are installed by policy, and ordinary users cannot disable or remove them. Verify the publisher and extension ID before assigning the policy.

1. Record any existing settings for the browser and confirm the extension is approved for the managed device.
2. Set Chrome's **ExtensionInstallForcelist** policy in your management tool. The original Windows note uses numbered string values. Those values belong under `HKLM\SOFTWARE\Policies\Google\Chrome\ExtensionInstallForcelist`, one entry per number.
3. Use one `extension-ID;update-URL` entry for each approved extension. The original's two recordings use the Chrome Web Store update service. Treat the example entries as source records and verify that those extensions are still listed and approved before adding either.
4. Reload the policies at `chrome://policy`. Confirm Chrome reports `ExtensionInstallForcelist` and each entry you intend to manage. Check the installed extension at `chrome://extensions`.
5. To reverse your change, remove the affected entry through the same management channel and reload policies. Keep other administrators' entries intact.

[Chrome Enterprise policy reference](https://chromeenterprise.google/policies/#ExtensionInstallForcelist) · [Set Chrome app and extension policies on Windows](https://support.google.com/chrome/a/answer/7532015?hl=en)
