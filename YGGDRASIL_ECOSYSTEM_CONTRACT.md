# YGGDRASIL_ECOSYSTEM_CONTRACT — 7-App Compatibility & Synchronized Update Governance

> **Effective:** `2026-12-30` (synced `2027-01-01` for `Lilith v1.0.0` + `Eve v1.228.0`) · **Canonical Status:** Binding across the **Yggdrasil** ecosystem.
> **Applies to:** `Seidr`, `Grimnir`, `eitri`, `Eve`, `Hovering Lab`, `Bifrost`, and `Lilith`.
> **Explicitly Excluded:** **Published `Hovering.app`** (`127.0.0.1:8793`, repo `/Users/Main/projects/Advanced Vibe Coding/Hovering`). Published `Hovering` is shipped customer software and MUST remain untouched by Yggdrasil changes (any optional bridge with it lives strictly inside external add-ons such as `~/.hovering/addons/`).

---

## 1. Canonical Membership & Loose Identity Map

| # | App | Role in Yggdrasil | Repo Path | Bundle / Binary | Canonical Port / Address | Auth / Token File |
|---|---|---|---|---|---|---|
| 1 | **Seidr** | Spec, slice & contract referee (`seidr verify`, `seidr-mcp`, `--notify-ecosystem`) | `/Users/Main/projects/Advanced Vibe Coding/seidr` | `/Applications/SEIDR.app`, `~/.local/bin/seidr` | CLI / MCP (`seidr_ecosystem_apps`) | N/A (`EVE_GATEWAY_TOKEN` optional for `--notify-ecosystem`) |
| 2 | **Grimnir** | Disk, `_Quarantined`, orphan & RAM/CPU guardian | `/Users/Main/projects/Advanced Vibe Coding/grimnir` | `/Applications/Grimnir.app`, `~/.local/bin/grimnir` | `grimnir://` + CLI / MCP | `~/.ssh/id_eve_grimnir_ro` (Dispatch RO) |
| 3 | **eitri** | 23-Studio deterministic media & dev production engine (lowercase `"eitri"` canonical string) | `/Users/Main/projects/Advanced Vibe Coding/eitri` | `/Applications/eitri.app` | `http://127.0.0.1:8815` (`8816..8838` slices) | Localhost studio API |
| 4 | **Eve** | Central AI orchestrator, Event Bus, Dispatch relay & Tailscale MCP | `/Users/Main/projects/Advanced Vibe Coding/eve` | `/Applications/Eve.app`, Dispatch `100.112.181.103:8787` | `http://100.112.181.103:8787` (bridge `:8795`) | `~/.eve/remote_gateway_token` (`X-Eve-Token`) |
| 5 | **Hovering Lab** | Internal workspace hub (`Yggdrasil` Hub + `Keys & Macros` / optional `Hardware Deck` 36+6+6) | `/Users/Main/projects/Advanced Vibe Coding/Hovering-Lab` | `/Applications/Hovering Lab.app`, `co.hovering.lab` | `http://127.0.0.1:8796`, `hoveringlab://` | `~/.hovering-lab/loopback_token`, `~/.eve/hovering_lab_bridge.json` |
| 6 | **Bifrost** | Standalone lightweight Swift 6 browser (`v2.3.1`: AI Protocol v2, uploads/downloads -> Grimnir `download.finished`, 28d Google/Apple SSO, continuous voice + Draft Pad, website-first autocomplete, `→ eitri`, hibernating tabs) | `/Users/Main/projects/Advanced Vibe Coding/Bifrost` | `/Applications/Bifrost.app`, `co.alra.bifrost` | `http://127.0.0.1:8794`, `bifrost://` | `~/.bifrost/loopback_token`, `~/.eve/browser_bridge.json` |
| 6b *(Sub-service)* | **Mimir** | Eve-owned Dispatch headless WebKit scraper/automation daemon (`origin/mimir`, no GUI/Main install) | Dispatch (`origin/mimir`) | `~/.eve/bin/Mimir` (`co.alra.mimir` LaunchAgent on Dispatch) | Dispatch loopback `127.0.0.1:8797` (proxied via Eve `:8787`) | `~/.eve/mimir_token`, `~/.eve/mimir.json` |
| 7 | **Lilith** | Standalone decoupled NSFW-exclusive companion (OpenRouter ZDR + RunPod `LUSTIFY!`/`Wan2.2` → `/NSFW/`). **Blind-bridge privacy invariant:** only exposes `/health`, metadata `/api/lilith/status`, Mac↔iOS note sync `:8799`, and SFW-scrubbed `~/.lilith/sfw_pulse.json`; never shares explicit chats, prompts, or `/NSFW/` paths with Eve or other siblings. | `/Users/Main/projects/Advanced Vibe Coding/lilith-ios` | `/Applications/Lilith.app` (`studio.alra.lilith.mac`) + `LilithApp` (`studio.alra.lilith.ios`) | `http://127.0.0.1:8799`, `lilith://` | `~/.lilith/bridge_token` (`X-Lilith-Token`) |

> **Isolation Rule for Published `Hovering`:**
> Published `Hovering` (`/Applications/Hovering.app`, bundle `co.bridgedeck.hovering`, port `:8793`, `~/.hovering/loopback_token`) is **NOT** a member of Yggdrasil. Neither `Hovering Lab` (`:8796`) nor `Bifrost` (`:8794`) may share its port, bundle ID, token path, or repo changes.

---

## 2. Hard Architectural Invariants (Never Violate)

1. **Zero Merged Codebases & Zero Cross-Repo Imports:** Each of the 6 apps keeps its own Git repository, build toolchain, vertical capability slices, and release artifact. Cross-app communication occurs exclusively over loose **HTTP/REST, SSE, WebSocket, MCP, URL scheme, or CLI JSON** contracts.
2. **Canonical String & Identifier Lock:**
   - `eitri` is always lowercase `"eitri"` in `canon.lock.json`, health keys, and event sources.
   - Ecosystem event keys use snake_case app IDs: `"seidr"`, `"grimnir"`, `"eitri"`, `"eve"`, `"hovering_lab"`, `"bifrost"`.
3. **Network & Security Posture:**
   - Loopback bridges (`:8794`, `:8796`, `:8815`) reject browsers via `Host` allowlist (`127.0.0.1` / `localhost`), reject non-empty `Origin:` headers (`403`), and require `0600` bearer/custom header tokens on mutating endpoints.
   - Native Swift/Python loopback & Tailscale clients MUST bypass macOS system proxies (`URLSessionConfiguration.ephemeral` with empty proxy dict / `urllib.request.ProxyHandler({})`).
   - Apps talking from Main to Dispatch Eve (`http://100.112.181.103:8787`) MUST NOT include `NSAllowsLocalNetworking` alongside `NSAllowsArbitraryLoads=true` (macOS suppresses non-local LAN HTTP when `NSAllowsLocalNetworking` is present).
4. **Protected Orphan Exclusion:** `Grimnir` (`AppUninstallerService.swift` & `GrimnirModels.swift`) MUST always protect both `"hovering"` and `"hovering-lab"` / `"hovering lab"` / `"co.hovering.lab"`, `"bifrost"` / `"co.alra.bifrost"`, and `"mimir"` / `"co.alra.mimir"`.
5. **Mimir Dispatch-Only Sub-Service Posture:** `Mimir` runs exclusively headless on Dispatch (`127.0.0.1:8797`, `co.alra.mimir`), surfaces health & telemetry via Eve's `/api/ecosystem/status` (`apps.mimir`), and is NOT installed on Main or given a desktop GUI/tray icon; siblings use it exclusively via Eve `:8787`.

---

## 3. Mandatory Synchronized-Update Propagation Matrix

Whenever any Yggdrasil app changes a contract surface, **the updating engineer/agent MUST inspect and update every dependent consumer in the remaining 5 apps in the same task before marking the work done**:

| If You Change... | Mandatory Sibling Files to Audit & Update Together |
|---|---|
| **Port, Bundle ID, URL Scheme, or Token File Path** | • `eve/slices/remote_gateway/ecosystem_routes.py`, `eve/slices/hovering_bridge/__init__.py`, `eve/slices/web_browser/live_bridge.py`, `eve/shared/config.py`<br>• `eitri/shared/ecosystem_bridge.py`<br>• `grimnir/Sources/GrimnirCoreKit/EcosystemBridge.swift`<br>• `seidr/Sources/VerifierEcosystem/EcosystemNotifier.swift`<br>• `Hovering-Lab/Sources/HoveringApp/HoveringAppMain.swift` & `Sources/Slices/EcosystemSlice/`<br>• `Bifrost/Sources/BifrostCoreKit/BifrostEcosystemClient.swift` & `BifrostAppMain.swift` |
| **Eve Event Bus Schema (`/api/ecosystem/events`, `/api/ecosystem/status`)** | • `eve/slices/remote_gateway/ecosystem_routes.py` + `gateway_app.py`<br>• `eitri/shared/ecosystem_bridge.py` + `ui/js/modules/eve-copilot.js`<br>• `grimnir/Sources/GrimnirCoreKit/EcosystemBridge.swift`<br>• `seidr/Sources/VerifierEcosystem/EcosystemNotifier.swift`<br>• `Hovering-Lab` `EcosystemSlice` + `HoveringLabHTTPHandlers.swift`<br>• `Bifrost` `BifrostEcosystemClient.swift` |
| **Bifrost Command / Handoff Payload (`/browser/command`, `/api/browser/handoff`)** | • `Bifrost/Sources/Slices/BifrostTabsSlice/BifrostEngineStore.swift` + `BifrostAppMain.swift`<br>• `eve/slices/web_browser/live_bridge.py` + `slices/remote_gateway/browser_routes.py`<br>• `eitri/shared/eve_copilot_bridge.py` + `shared/ecosystem_bridge.py` + `ui/js/modules/eve-copilot.js` |
| **Grimnir Proposals or Orphan Allowlist** | • `grimnir/Sources/GrimnirCoreKit/AppUninstallerService.swift` & `GrimnirModels.swift`<br>• `eve/shared/grimnir_proposals.py` + `slices/grimnir_bridge/__init__.py` |
| **Seidr App Registry or MCP Tools (`seidr_ecosystem_apps`)** | • `seidr/Sources/VerifierEcosystem/EcosystemNotifier.swift` + `SeidrMCPServer.swift` + `EcosystemRunnerApp.swift`<br>• `eve/slices/seidr_bridge/__init__.py` |

---

## 4. Mandatory Verification Gate Before Completing Any Yggdrasil Change

After updating an app and propagating contract changes to dependent siblings:

1. Run the static + live Yggdrasil contract checker:
   ```bash
   python3 "/Users/Main/projects/Advanced Vibe Coding/ALRA-core/scripts/verify_yggdrasil_contracts.py"
   python3 "/Users/Main/projects/Advanced Vibe Coding/ALRA-core/scripts/verify_yggdrasil_contracts.py" --live
   ```
2. Run each modified app's native suite (`qa_test_runner`, `pytest`, `swift run ...Tests`, `seidr verify`) and verify live bundles/daemons (`/Applications/Bifrost.app`, `/Applications/Hovering Lab.app`, `/Applications/Grimnir.app`, `~/.local/bin/seidr`, `eitri :8815`, Dispatch `Eve :8787`).
3. Confirm published `Hovering` (`/Users/Main/projects/Advanced Vibe Coding/Hovering` and `/Applications/Hovering.app`) shows **zero unintended diff**.
4. Record the cross-app delta in the modified repos' `README_AI_HANDOFF.md` and `ALRA-core/README_AI_HANDOFF.md` §8, then commit cleanly.
