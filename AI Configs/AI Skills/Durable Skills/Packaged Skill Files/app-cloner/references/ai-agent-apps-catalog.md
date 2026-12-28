# AI Agent & Desktop Apps — Inheritance vs. Isolation Catalog

Illustrative file-level audit hints for what may be authorized to inherit/share (Persistent Memory, Skills, Rules, Plugins, Global Settings, Binaries) vs. what must remain strictly isolated (Login Credentials, OAuth Sessions, Locks, Caches, Downloads, Temp) for major AI agent apps and generic desktop apps.

---

## 1. Universal Inheritance vs. Isolation Contract

Before syncing ANY file from Original → Clone, classify it into one of three buckets:

| Bucket | Action on Every Launch | Examples |
| :--- | :--- | :--- |
| **A. Approved project-only data** | Verified same-owner scope through a trusted adapter or separate project-only store | Shared local project scope only; private account, organization, history and credential state remain isolated |
| **B. Approved inheritance** | Staged reviewed manifest or exact safe leaf preference merge while idle | Approved non-secret rules, skills, plugin packages and UI preferences; preserve all local entries and hold conflicts |
| **C. Strictly Isolated (NEVER Sync/Overwrite)** | Private per-clone; **never** touched by sync scripts | OS Credential Manager / Keychain / Secret Service tokens, DPAPI `Protect/`, browser cookies, `Local State`, `Network/`, `plugin-secrets.json`, `credential-user-scope`, `remote_plugin_sync_state.json`, `installation_id`, lockfiles, scheduled cron `sidecars`, `remoteControlHostname`, Downloads, `TEMP`/`TMP` |

---

## 2. Per-App Inheritance & Isolation Maps

These are supplied discovery hints, not verified current vendor filesystem contracts. Inspect the installed release and consult current vendor documentation before acting; never enumerate or print secret values.

### A. Google Antigravity (Desktop App / Hub)
- **Layer 3 Credential Store (MUST ISOLATE):**
  - Windows Credential Manager: `gemini:antigravity-unified` and `antigravity.plugins:*`
  - macOS Keychain / Linux `org.freedesktop.secrets`: equivalent unified session & plugin OAuth entries
  - Profile auth/session files: `AppData\Roaming\Antigravity\credential-user-scope`, `plugin-secrets.json`, `Local State`, `Network\`, `.gemini\antigravity-unified-session`, `.gemini\antigravity\installation_id`, `.gemini\config\remote_plugin_sync_state.json`
- **Eligible Knowledge & Behavior (approved only):**
  - **Persistent Memory Vault:** Share only an explicitly authorized project scope through an owner-bound adapter; no broad raw-vault ACLs.
  - **Rules & Skills:** Compare reviewed `~/.gemini/config/rules/` and `~/.gemini/config/skills/` manifests and sync approved changes only; preserve local additions.
  - **Plugins:** Review package manifests and integrity, install approved non-secret packages via supported mechanism. Do not copy an entire plugin registry, credentials or activation state.
  - **Global Settings (Retroactive):** Review exact UI preference leaf keys only; permissionPreset, autoExecutionPolicy, browser controls, sandbox, remote controls and schedules stay clone-local and unchanged.
  - **MCP Definitions:** Review and explicitly approve each non-secret server definition in `mcp_config.json` (never copy inline API keys; configure approved credentials separately in the target account through a supported secret store).
- **Binary Update Parity:** Compare `<MainApp>/version` vs. `<CloneApp>/version` and use the supported updater or verified staged copy while idle.

### B. Claude Desktop
- **Layer 3 Credential Store (MUST ISOLATE):**
  - OS Credential Manager / Keychain / Secret Service session cookies + Electron `userData` (`%APPDATA%\Claude` / `~/Library/Application Support/Claude` / `~/.config/Claude`) including `Network/Cookies`, `Local Storage`, `IndexedDB`.
- **Eligible Knowledge & Behavior (approved only):**
  - **MCP Servers, Local Skills & Shared Memory MCP:** Review and explicitly approve each non-secret server definition in `claude_desktop_config.json` before installing it (pointing local filesystem/memory MCP servers at the approved scoped Persistent Memory folder!) and share local Claude skills/extensions directories where present.
  - **Global UI/App Preferences:** Merge only explicitly allowlisted ordinary UI leaf keys while leaving `cookies`, `session`, and `Cache` strictly isolated.
- **Cloud-Memory Honesty Clause:** Claude's remote account-level cloud memory/projects live on Anthropic's servers per signed-in account and cannot be merged locally; any approved same-owner project continuity requires a verified scoped local adapter; private remote data stays separate.

### C. ChatGPT Desktop / OpenAI Codex Desktop
- **Layer 3 Credential Store (MUST ISOLATE):**
  - Windows Credential Manager / macOS Keychain / Linux keyring OAuth tokens, MSIX/Electron `Local State`, `Network/Cookies`, `Session Storage`, and `~/.codex/auth.json`.
- **Eligible Knowledge & Behavior (approved only):**
  - **Shared Skills, Rules & Instructions:** Review approved `~/.codex/skills/`, `~/.agents/skills/`, and UI preference changes; preserve approval mode, sandbox and MCP server definitions, exclude auth.json and account tokens.
  - **Persistent Memory Vault:** Use verified same-owner scoped project access only; keep private ledgers and remote account memory separate.
- **Cloud-Memory Honesty Clause:** OpenAI's server-side ChatGPT Memory is bound to each remote OpenAI account; only authorized same-owner project context and reviewed skills may be shared through a scoped adapter.

### D. Cursor / VS Code / Windsurf (Electron AI IDEs)
- **Layer 3 Credential Store (MUST ISOLATE):**
  - OS Keyring / `safeStorage` DPAPI keys + `state.vscdb` auth tokens + `--user-data-dir` (`Cookies`, `Local State`, `CachedData`).
- **Eligible Knowledge & Behavior (approved only):**
  - **Extensions / Plugins:** Install approved extensions from verified sources or stage a reviewed non-secret manifest, only where supported.
  - **Global Settings, Keybindings, Snippets & Rules:** Review exact preference leaf keys in User/settings.json; review executable keybindings, snippets and rules individually before syncing. Preserve local differences and credentials. Shared memory requires same-owner scope-bound adapter.
- **Downloads & Temp:** Route `TEMP`/`TMP`, extension caches, and workspace storage onto the chosen non-system SSD.

### E. Gemini CLI / Perplexity Desktop / Generic Electron & Native Apps
- **Gemini CLI:** Share reviewed `~/.gemini/skills/`, `GEMINI.md` rules, and explicitly approved Persistent Memory scopes; isolate `~/.gemini/oauth_creds.json` and OS keyring per clone user/profile.
- **Perplexity Desktop:** Isolate `.perplexity/profiles/` auth & OS keyring; review local model selection and endpoint settings separately; changing endpoints may expose data and requires explicit scope approval. Verify actual app schema.
- **Generic Electron / Chromium Apps (Slack, Discord, Notion, Obsidian, Postman, Telegram, etc.):**
  - **Isolate:** Supported independently authenticated OS user/profile, verified keyring and app-specific data path, with `Downloads` + `TEMP`/`TMP` + `Cache` on the chosen fast SSD.
  - **Inherit:** Verified upstream binaries using supported updater and any user-requested shared theme/plugin/extension folders (never cookies/tokens).

---

## 3. Safe Surgical Preference Merge

The optional pure helper `scripts/preferences.py` accepts reviewed source and destination JSON objects plus an explicit set of approved ordinary preference keys. It returns a proposed object and performs no file I/O. It uses a narrow known UI preference allowlist; verify actual app schema and types before invoking it. No account fields, permissions, sandbox, plugin registry, schedules, auth or MCP definitions are copied. Preserve destination values and additions, even when a source field is missing. Unknown keys require a separately reviewed vendor-specific adapter; do not broaden the helper to whole nested blocks.

```python
from preferences import merge_preferences
proposal = merge_preferences(source_config, clone_config, {"theme"})
```

Validate and preview the diff without exposing private values, verify app idle and exact base revision, capture a private checkpoint, apply the approved diff with an atomic or provider-guarded write, and verify readback. No blind mirroring, recursive deletion, or overwriting clone-local files. Preserve the destination’s existing security settings and schedules; review plugin code and approved configuration separately. Keep restoration backups only within the private 180-day retention policy and respect earlier erasure.
