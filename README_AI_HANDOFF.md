# README_AI_HANDOFF — ALRA / EVE / LOPTR Living Context & Architecture Recap

> **Canonical Git Source:** `/Users/Main/projects/Advanced Vibe Coding/ALRA-core/README_AI_HANDOFF.md` (symlinked at `/Users/Main/projects/Advanced Vibe Coding/README_AI_HANDOFF.md`)  
> **Companion Core Files:** [NOW.md](/Users/Main/projects/Advanced%20Vibe%20Coding/ALRA-core/NOW.md) · [DECISIONS.md](/Users/Main/projects/Advanced%20Vibe%20Coding/ALRA-core/DECISIONS.md) · [alra_v5_0/](/Users/Main/projects/Advanced%20Vibe%20Coding/ALRA-core/strategy/alra_v5_0)  
> **Last Updated:** `2026-12-26` (as of `eve v1.197.2` / `eitri v2.101.0` / `ALRA OS v5.0`)  
> **Rule for Every AI Session:** Use **1 Task = 1 Fresh Chat**. Read `NOW.md` + this file (plus the target repo's `README_AI_HANDOFF.md` & `git log -n 5`) at session start instead of keeping multi-week conversations. Whenever meaningful work finishes, update `README_AI_HANDOFF.md` (and `NOW.md` / `DECISIONS.md` if strategic), append a short bullet to **§8 Living Update Log**, and commit cleanly. Never store API keys, tokens, or secrets in any Git repo (`env-vars-copy.txt` lives locked at `~/.eve/env-vars-copy.txt`).

---

## 1. Identity, Philosophy & Active Ventures (`ALRA LLC OS v5.0`)

Canonical business docs live at `/Users/Main/projects/Advanced Vibe Coding/ALRA-core/strategy/alra_v5_0/` (symlinked on Desktop at `/Users/Main/Desktop/alra/alra MD docs/alra_v5_0/`, containing `README_v5_0.md`, `AlRa_Canonical_Facts_v5_0.md`, `AlRa_Pacing_and_Distribution_v5_0.md`), superseding `alra_v4_0/`.

- **Operator & Thesis:** U.S.-based founder (`Alberto`), technical quality background (**Figma** day job = walled `MONDAY` runway), building on a **shoestring budget** at the intersection of **technology, storytelling, design, and creative media**. Zero client consulting / agency work.
- **Core Bottleneck Rule (Distribution > Drafting):** Creating in private or sharing only with busy friends does not compound. Work is only done once shipped to a **real public audience** (audio, visual, web, app, or game first; physical products later once distribution justifies tooling).
- **Entity & Desk Separation (Strict Firewalls):**
  - **`ALRA LLC` (`alra.studio`):** Parent SFW holding umbrella.
  - **`EVE` (Graduated / Independent):** Local-first AI companion + orchestration OS (`Dispatch` + `Main` + `iPhone` + scale-to-zero `RunPod` + allowlisted self-`SMS` backup). Supersedes retired `Arturito`.
  - **`LOPTR` (Incubator & Production Studio Hierarchy):** Loki's other name. Holds **separate, non-merged wings** under one parent umbrella (preserve each wing's identity and boundaries):
    - **Tech, Interfaces & Games Wing:** `Hovering` (fka `Deck`), `Eitri`, `video-games`, web/app tooling.
    - **`Trickster` Wing (`Trickster.co/` — Absorbed):** Fiction, narrative storytelling, films, series, comics, and prints (*kept strictly separate from `Loopean`*).
    - **`Loopean` Wing (`loopean-relay/` / `CHROS.co/` non-fiction essays — Absorbed):** Non-fiction video essays, commentary, and cultural analysis (*kept strictly separate from `Trickster`*).
    - **Incubating Media Ventures:**
      - **`MOGGY` (reborn from `Tuneout`):** Slow living, sleep/rest storytelling, publications, and future calm physical goods.
      - **`OYELO`:** Free, zero-paywall AI-assisted audio news podcasts (multi-country/LatAm).
      - **`PODIO` (legacy slug alias `callisto`):** Women's sports audio-first media & future merchandise.
  - **`MONDAY` (Walled Employer Desk):** Figma day job (`Work_monday/`). Never mixes IP, code, or files with `ALRA LLC`.
  - **`FRIDAY` (Personal OS):** Health, workouts, rest, continuous AI/tech edge learning, personal craft (writing/speaking/directing), relationships, and **strictly local-only** financial tracking (`~/.eve/progress.db`).
  - **`NSFW` (Completely Air-Gapped Private Realm):** Isolated Peach Mode memory (`slug='nsfw'`), `/Volumes/Extreme SSD/NSFW/`, blocked outbound external sends, and strict 1-hour auto-purge on casual/NSFW uploads.
- **Retired / Dismissed (Do Not Reactivate):** `Pa'lláYa` (Venezuela cross-border impractical from U.S.), `Amperion` & `v4.0 Chros` energy freight/tier (archived with `v4.0`), `Tuneout` (-> `MOGGY`), `Arturito` (-> `EVE`). *(Note: `Trickster` [fiction] and `Loopean` [non-fiction] are NOT dismissed—both were absorbed into `LOPTR` as separate, unmerged wings.)*

---

## 2. Repos, Verified Versions & Hardware Topology

### Core Repositories (`/Users/Main/projects/Advanced Vibe Coding/`)
| Component | Path | Latest Verified Commit / Version | Role |
|---|---|---|---|
| **Eve** | `/Users/Main/projects/Advanced Vibe Coding/eve` | `v1.197.2` | Gateway (`:8787`), provider router, memory/desks, macOS `Eve.app`, iOS `EveIOSApp` |
| **Eitri** | `/Users/Main/projects/Advanced Vibe Coding/eitri` | `v2.101.0` | 5-medium creative studio (storyboard marquee multi-select, 12 Blender/MPFB2 archetypes + live customizer/generator, 15 morph facial expressions, 22 intimate 3D poses, OpenPose, LUSTIFY!/RealVis/Flux/NoobAI-XL, Wan2.2, ACE-Step, NLE, Kokoro, Godot/HTML5, RunPod bridge) |
| **Grimnir** | `/Users/Main/projects/Advanced Vibe Coding/grimnir` | `f8d3eca` (`v1.3.1`) | Asset indexer, duplicate/broken-file audit, Extreme SSD folder/cover hygiene, TrashGuard |
| **Huginn + Munnin** | `/Users/Main/projects/Advanced Vibe Coding/huginn-munnin` | `d52991f` | Spec-first governance (`huginn_amend`, 6-layer `munnin_verify`, `huginn_bless`, `.spec/`) |
| **Hovering** *(fka Deck by loptr)* | `/Users/Main/projects/Advanced Vibe Coding/Hovering` | `ac92a3b` (`v1.0.7` · `VERSION 1.0.8`) | Mac floating hover/dock/control station (replaces legacy `LOPTR.co/loptr-deck`) |
| **SEIDR** | `/Users/Main/projects/Advanced Vibe Coding/seidr` | `1ec5ab7` (Active CLI/MCP) | Architecture, zero cross-imports, AST & 800-line file budget enforcer (`swift-spec-runner`) |
| **ALRA Core** *(Private)* | `/Users/Main/projects/Advanced Vibe Coding/ALRA-core` | Private Core Repo | Master `README_AI_HANDOFF.md`, `NOW.md`, `DECISIONS.md`, & `strategy/alra_v5_0/` |

### Standalone Apps & Utility Programs (`/Users/Main/projects/Advanced Vibe Coding/`)
All reusable apps/tools live directly inside `/Users/Main/projects/Advanced Vibe Coding/` (each with its own `README_AI_HANDOFF.md` — never left inside `~/.gemini/`):
- **SEO Lens (`seo-auditor/`, `a79cda6`):** Tauri 2 + Rust + React 19 SEO auditor & AI copilot (`/Users/Main/Desktop/SEO Lens.app`).
- **Rain Mask Generator (`rain-mask-generator/`):** Offline deterministic weather particle MP4 loop generator (`/Users/Main/Desktop/RainMaker.app`).
- **Mac Cleanup Advisor (`mac-cleanup-advisor/`):** Local Spotlight/Trash cleanup dashboard prototype (later ported into `grimnir`).
- **Kokoro-Lite (`kokoro-lite/`) & `eve-kokoro/`:** Hybrid quantized ONNX TTS builder + standalone Apache/MIT C++ runtime (`bf_emma` / `ef_emma`).
- **Antigravity Mobile (`antigravity-mobile/`) & `agy-eve-bridge/` (`v0.2.0`):** Standalone Eve-independent SwiftUI iOS client (`studio.alra.antigravity.ios`) + Tailscale-guarded ACP streaming bridge (`:8795`) with WebSocket/SSE turn replay, paginated `session/load`, `session/fork`, live model/thought/mode switching, Projects/Diffs/Artifacts, and on-device dictation.
- **Eitri Creations Showcase (`eitri_all_creations_showcase/`):** Reference media renders across Eitri's 16 studios.

### Project Renames, Wings & Legacy Aliases
- `Deck` / `Deck by loptr` / `Atreyu` -> **`Hovering`** (`/Users/Main/projects/Advanced Vibe Coding/Hovering/`, supersedes `LOPTR.co/loptr-deck/`)
- **`Trickster` (Fiction Wing)** + **`Loopean` (Non-Fiction / Video Essays Wing)** -> Absorbed into **`LOPTR`** (`/Users/Main/projects/Advanced Vibe Coding/LOPTR.co/`) as **separate wings of the same studio** (keep hierarchy distinct; never merge Fiction and Non-Fiction wings together)
- `Tuneout` -> **`MOGGY`** (`/Users/Main/projects/Advanced Vibe Coding/MOGGY.studio/`)
- `Arturito` -> **`EVE`** (`/Users/Main/projects/Advanced Vibe Coding/eve/`)
- `Amperion` + `v4.0 Chros` (energy freight/tier) -> Parked / Dismissed (`alra_v4_0`)

### Dual-Host + Cloud Compute Setup
1. **`Dispatch` (16 GB Mac mini at `dispatch@100.112.181.103:8787`):**
   - Runs always-on `eve-gateway` (`v1.189.0`), iOS PWA/WebSocket remote bridge, Kokoro TTS (`bf_emma` EN / `ef_emma` ES), Whisper CLI STT, and always-on small Ollama models: `qwen2.5:3b`, `qwen2.5:7b`, `qwen2.5vl:3b`, `huihui_ai/qwen3.5-abliterated:9b`.
2. **`Main` (36 GB M4 Max Mac Studio + `/Volumes/Extreme SSD/`):**
   - Hosts `/Applications/Eve.app`, Xcode / iOS builds, and **idle-only** heavy compute offload (`HIDIdleTime >= 300s`, 1-job lock): Ollama `qwen2.5-coder:14b`, `huihui_ai/qwen3-abliterated:32b`, `huihui_ai/qwen3-vl-abliterated:8b`, plus local FLUX/SDXL/Wan2.2 5B/ACE-Step 1.5/DeepFilterNet3/Real-ESRGAN/RIFE/Depth Anything V2.
3. **`RunPod` (Serverless Flex GPU, `workersMin = 0` = `$0/hr` idle, `$15.00` cap):**
   - `100 GB` EU-RO-1 network volume (`jx5dj4zo7q`) configured in `~/.eve/runpod_media.json` (`spent_usd: 0.4607` tracked so far):
     - Images (`p9adw08mgvk3u6`): `FLUX.1-dev` + `LUSTIFY! v7 (GGWP)` (photoreal, OpenPose + FaceID) + `NoobAI-XL v1.1` (SFW & NSFW 2D anime + OpenPose).
     - Video (`8mvn1m1i69b5pk`): `Wan 2.2 14B` (I2V/T2V).
     - Lip-sync (`66uup6swntk80b`): `LatentSync 1.5`.
4. **Cloud Fallbacks:** OpenRouter (`openrouter/free`) and Google Gemini (`gemini-3.1-flash-lite`, `gemini-omni-1.2-flash`), gated cleanly out of NSFW turns.

---

## 3. Storage & Pipeline Rules (No Exceptions)

- **Tiered Execution Priority:** **Tier 1 Local Deterministic** (`Eitri` DSP, COCO-18 OpenPose puppets, Midjourney cutout packs, `NLE`, `Grimnir`, `SEIDR`) -> **Tier 2 Local AI ($0)** (`Dispatch` / idle `Main`) -> **Tier 3 External AI / RunPod** (only when local cannot deliver or explicit ask).
- **Stage Production Order:** Script & Beats -> Rough Storyboard (`Eitri` COCO-18 puppets + camera framing + `@Ref` cutouts) -> Hero Still #1 (locked face/consistency anchor) -> Remaining Sequenced Stills -> Voice Audio (when lip-synced) -> Video (`Wan 2.2`) -> Lip-Sync (`LatentSync 1.5`) -> Music/SFX/NLE Final Cut.
- **Stage Gates & Human Control (`50% Hybrid` Default):**
  - Scripts start `manual_only`; `Storyboard`, `Hero Still #1`, and `Stills` pause at checkpoints with horizontal stage-path cards and draggable/expandable Canvas inspection.
  - Supports **`Approve Only`** (unlocks stage without auto-launching next), **`Approve & Continue`**, and **`Reject & Redo`**, plus per-item thumbs up/down + intentional attribution blame (feeding Genome Arena tuning without false self-poisoning), and up to `max_retries = 3` Best-of-3 recovery.
- **Salesforce-Style Unified Storage (`/Volumes/Extreme SSD/`):**
  - **SFW:** `/Volumes/Extreme SSD/ALRA Studio/` (`01 Audio & Music/`, `02 Video/`, `03 Images & Design/`, `04 Documents & Scripts/`, `Projects/<slug>/`).
  - **NSFW:** `/Volumes/Extreme SSD/NSFW/` (identical category + `Projects/<slug>/` layout, physically separate).
  - Every deliverable lives physically once inside a named deliverable subfolder under its Category (zero loose files at root), linked via 0-byte relative symlinks into `Projects/<slug>/`, with squircle `cover.png` + Finder folder icons.

---

## 4. Key Recent Changes & Current State (`v1.174` -> `v1.189.0`)

- **Coffee Mode vs. Peach Mode (`v1.188.0–v1.189.0`, just finished today):**
  - `Coffee Mode` = default composed/wry coworker baseline; `Peach Mode` (`🍑`, `peach mode`, `peach emoji`, plus Whisper STT variants like `beachy`/`pitchy`/`bitchy`, or `nsfw` Desk) = explicit adult lane routed locally to abliterated Qwen (`coffee mode` exits cleanly).
  - **Latest Fix (`v1.189.0`):** Sending a photo inside Peach Mode (or SFW chat) with an empty caption, `🍑`, or casual comment now stays strictly conversational (`route_role = "talk"`, neutral `[ATTACHED IMAGE PATH]`, zero tools/studio-playbook hijack, zero fake *"let me run a quick pass with the local stack"* editing replies, and zero false `[Truth check: ...]` TTS prefixes on attached paths).
- **Mobile & Privacy Upgrades (`v1.185.0–v1.187.0`):**
  - Removed the `∞` continuous hands-free voice loop to prevent Dispatch RAM bloat; kept voice notes (`m4a`), text messages, in-bubble copy + thumbs up/down + feedback explanation, and Apple Vision OCR + VLM text extraction (`text_in_image`).
  - Added **Files / Photos / Camera** picker (`EveIOSCameraPicker`) in `EveIOSApp`.
  - Added **1-hour (`3600s`) NSFW TTL purge** (`purge_expired_nsfw_uploads`) on `/api/upload` + `media_provenance.jsonl` vs standard Dispatch retention for SFW uploads.
  - SMS bridge remains active strictly on the owner's allowlisted number; Slack integration is left inactive/optional.
- **Dashboards & Pacing (`v1.181.0`):**
  - 7 Desks (`EVE`, `LOPTR`, `MOGGY`, `OYELO`, `PODIO`, `FRIDAY`, `MONDAY`) unified around Time Invested (Donut chart), Created, Shipped Publicly, and Readiness in `~/.eve/progress.db`, queryable by Eve and exportable as CSV.

---

## 5. Mandatory Engineering Workflow (Never Skip)

Whenever editing code in `eve`, `eitri`, `grimnir`, `seidr`, `loptr-deck`, or `huginn-munnin`:
1. **Strict Vertical Capability Slices:** Zero cross-imports between `slices/*` (route cross-slice calls through shared helpers/registry). Every Swift & Python source file MUST stay **`<= 800` lines**.
2. **Huginn + Munnin Spec-First Governance:**
   - Call `huginn_amend` (with target `unit_ids`) **before** editing code.
   - Run full checks: `python3 scripts/qa_test_runner.py`, `python3 scripts/check_guide_tooltips.py`, `seidr verify --root . --format text`, and `cd swift_app && swift test` (when Swift changes).
   - Run `munnin_verify(project_root=..., test_run=True)` (`0` findings, `unrecorded_drift_count: 0`), then `huginn_bless`.
3. **Dual-Host Sync & App Builds (for `eve`):**
   - Commit cleanly on `Main` and run `bash scripts/sync_dispatch.sh` (pushes `origin/main`, syncs Dispatch, restarts gateway `:8787`, verifies `/health` `spec_revision`).
   - Only run `./scripts/build_eve_app.sh` or `./scripts/build_ios_app.sh` when `swift_app/` changes.

---

## 6. Current Frontiers & What We're Exploring Next

- Brainstorming and refining new product/content ideas under **`ALRA v5.0`** (`MOGGY`, `OYELO`, `PODIO`, `LOPTR`, `Hovering`) with focus on shipping to real public audiences rather than private drafting.
- End-to-end RunPod + Eitri test productions (`Script -> OpenPose Storyboard -> LUSTIFY!/FLUX Hero Anchor + Stills -> Wan 2.2 14B -> Kokoro -> LatentSync 1.5`) verifying timing, cost ledger accuracy, and zero-cross-contamination between `ALRA Studio/` and `NSFW/`.
- Continuous hardening of Eve's multimodal photo/voice chat, Canvas stage approvals, and Dashboard pacing telemetry.

---

## 7. Quick Verification Commands (When Checking Live State)

```bash
# Check Dispatch live gateway & spec revision
curl -s http://100.112.181.103:8787/health

# Run Eve full QA + Guide/Tooltip + SEIDR + Swift suite
cd "/Users/Main/projects/Advanced Vibe Coding/eve" && \
  python3 scripts/qa_test_runner.py && \
  python3 scripts/check_guide_tooltips.py && \
  seidr verify --root . --format text && \
  (cd swift_app && swift test)

# Sync committed Eve changes to Dispatch live
bash "/Users/Main/projects/Advanced Vibe Coding/eve/scripts/sync_dispatch.sh"
```

---

## 8. Living Update Log

- **`2026-12-26` (`eitri v2.101.0`, `eve v1.197.2` — MPFB2 Asset Packs, Live 3D Customizer, Exact Bone Refit & Eve Character Builder):** Configured MPFB2 System Asset Packs (eyes, lashes, brows, hair, skins, clothes) on `/Volumes/Extreme SSD/ALRA Studio/mpfb_user_data/`, shipped `blender_character_gen.py` + `storyboard.generate_blender_character` with soft female facial sculpting, `detailed_helpers=True` + `HumanService.refit` fixing all 12 archetype rigs so limbs/joints align 1:1 inside the mesh, `6` silhouette presets + live Top/Bottom/Hips/Waist/Ethnicity/Hair/Eye/Outfit UI (`Save to Cast` vs transient scene-only), 3-tier pelvis staging peg/proxy controls, and exposed `eve_cast_manage(op="generate_3d")` + playbook routing in `eve` (`53` eitri + `10` eve tests passing, Munnin `0` findings, Huginn blessed `v2.101.0`, live WebGL & Blender preview verified).
- **`2026-12-26` (`alberto-website` initialized):** Created `/Users/Main/projects/Advanced Vibe Coding/alberto-website/index.html` (symlinked at `/Users/Main/Desktop/Alberto's website.html`) with `README_AI_HANDOFF.md` and Git tracking; updated `agy-eve-bridge` (`acp_client.py` `_HANDOFF_SYSTEM_RULE` + `workspace.py` `ALRA-core` auto-registration) so mobile sessions automatically enforce 3-layer handoff updates.

- **`2026-12-26` (`eitri v2.98.0` — Live 3D Morph-Target & 2D Facial Expressions on All 12 Blender Mannequins):** Baked `14` MakeHuman facial expression shape keys (`warm_smile`, `angry`, `shocked`, `talking`, `skeptical`, `sad`, `shouting`, `smirk`, `afraid`, `tired`, `focused`, `pleasure`, `o_mouth`, `kiss`) onto all 12 archetype `.glb` meshes via 1:1 UV-KDTree transfer, rendered `168` tight-cropped RGBA expression sheets (`expressions/<stem>/<emo>.png`), and wired `syncGlbEmotionToRig` (`glb-rig-loader.js?v=3`), `Puppet3DMannequin.setEmotion` + crown-lifted head handle (`puppet-3d-mannequin.js?v=10`), and seamless 2D pill expression swapping (`animatronic-stage.js?v=64`, `animatronic_puppet.py`, `slice.js`; `117 passed, 1 deselected` pytest, Munnin `100.0`, Huginn blessed, live Chrome WebGL + 2D verified).
- **`2026-12-26` (`eitri v2.97.0` — Expanded Suggestive & Two-Actor Intimate 3D Poses):** Expanded `Suggestive & Intimate` 3D mannequin poses to `22` presets (`kneel_oral`, `bed_oral_prone`, `bed_oral_side`, `cowgirl_upright`, `reverse_cowgirl`, `sixty_nine_top`, `sixty_nine_bottom`, `missionary_receive`, `missionary_press`, `spoony_curl`, `lotus_embrace`, `standing_carry` added across `puppet_3d.py` & `puppet-3d-mannequin.js`; `50 passed` pytest, Munnin `100.0`, Huginn blessed, live Chrome WebGL verified).
- **`2026-12-26` (`eitri v2.96.0` — Suggestive & Intimate 3D Poses):** Added `10` suggestive/intimate 3D staging poses (`pinup_sway`, `bent_tease`, `all_fours_arch`, `kneel_arch`, `lap_straddle`, `mounted_lean`, `spread_recline`, `supine_legs_up`, `prone_hips_up`, `wall_brace`) under a dedicated `Suggestive & Intimate` category across `puppet_3d.py` and `puppet-3d-mannequin.js` (`50 passed` pytest, Munnin `100.0`, Huginn blessed, live Chrome WebGL verified on `woman_curvy_latina.glb`).
- **`2026-12-26` (`eitri v2.95.0` — Canvas Marquee Multi-Select + 12 Bare Blender Mannequin Saved Cast):** Added `⬚ Select` + `↖ Move` canvas pointer tools (synced across top toolbar and Paint bar), Shift+click toggling, expandable marquee rectangle selection, and `SbMultiSelect` group move/flip/duplicate/delete; rendered studio RGBA transparent previews (`*_preview.png`) for all 12 Blender/MPFB2 archetypes and replaced the cartoonish Saved Cast SVGs & 2D spawns (including auto-migration of legacy 4-detective vault rosters) with bare Blender mannequins ready for 2.5D skin drops (`50 passed` pytest, Munnin `100.0`, Huginn blessed, live Chrome verified).
- **`2026-12-26` (`eitri v2.94.0` — 12 Demographic & Body-Type Blender `.glb` Archetypes + Parallel 2.5D/3D Stage):** Generated 12 rigged, sculpted Blender/MPFB2 `.glb` archetypes (`/Volumes/Extreme SSD/ALRA Studio/eitri_asset_pack/characters/archetypes/`, covering `women` ×6, `men` ×4, `children` ×2), upgraded `storyboard.list_3d_models` with demographic classification/sorting, replaced default cast starters in `animatronic_puppet.py` & `animatronic-stage.js` while preserving `cast_id`s, generalized `.rig:` bone matching in `glb-rig-loader.js`, added grouped `Women (3D)`/`Men (3D)`/`Children (3D)` selectors + true `.glb` physical height scaling in `puppet-3d-mannequin.js`, and wired 1-click `3D Demographic Archetype (Blender)` + `Open 3D Pose` into Cast (`50 passed` pytest, Munnin `100.0`, Huginn blessed, verified in live headless Chrome WebGL alongside 2.5D cutouts). Building on `v2.91.0–v2.93.0` (`Three.js` `GLTFLoader`, zoom-safe external `#sb3dExternalDock`, compact draggable `31px` pill bar).
- **`2026-12-26` (`antigravity-mobile v0.1.0`, `agy-eve-bridge v0.2.0`, `eve v1.197.1`):** Shipped standalone SwiftUI iOS app (`studio.alra.antigravity.ios`) with 5 vertical capability slices (`AgyCoreKit`, `AgySessionsSlice`, `AgyChatSlice`, `AgyProjectsSlice`, `AgyArtifactsSlice`, `AgySettingsSlice`), upgraded `agy-eve-bridge` (`0.0.0.0:8795` Tailscale/LAN-guarded) with WebSocket/SSE streaming + replay buffer, paginated `session/load`, `session/fork`, live `model`/`thought_level`/`mode` config, `GET /api/models`/`usage`/`projects`/`diff`/`artifacts`, `/api/uploads`, and turn-scoped `caffeinate -i` (`14 passed` pytest), synced `eve/slices/agy_bridge` (`13 passed` `test_agy_bridge.py`, `855` SEIDR checks, Munnin `100.0`, Huginn blessed), verified `swift test` (`3 passed`), simulator screenshot, and Release `.xcarchive`.

- **`2026-12-26` (`eitri v2.76.0` — Embedded $0 Offline MIT `Three.js` 3D Mannequin Viewport + Headless Python 3D FK/Depth/OpenPose Engine):** Built and verified the offline Three.js 3D Mannequin Viewport right inside Eitri's Storyboard Stage (`ui/slices/storyboard_stage/three-min.js`, `puppet-3d-mannequin.js`, `slice.js`, `animatronic-stage.js`, `slice.css`) featuring sculpted anatomical female/male volumes (`slim`..`voluptuous`..`obese`), `chest_down_only` head omission, 360° & 55° POV camera orbits, direct joint drag & Euler sliders, WebGL Depth + projected COCO-18 OpenPose capture, and matching headless Python FK engine (`supporting_tools/storyboard_stage/puppet_3d.py`, `collision_and_promote.py`, `slices/storyboard_stage/__init__.py` `storyboard.puppet_3d_pose` tested live through Eve (`eve_eitri_run`), `22 passed` pytest, Munnin `100.0`).
- **`2026-12-26` (`eitri v2.75.1` — Standalone Empty-Canvas Cutout Drops & Cohesive On-Top Body Layering):** Removed fallback puppet hijack in `library-browser.js` (`sbCanvasDrop` + `findDropHitPuppetId` + `spawnCutoutAt` in `slice.js`) so dragging any cutout onto empty stage—or any non-body prop/creature anywhere—always drops it as a standalone asset right at the cursor; replaced shredded oval limb slicing in `drawTexturedPuppetBody` (`animatronic-stage.js`) and `_render_textured_puppet_body` (`animatronic_puppet.py`) with intact cohesive Midjourney cutout layering cleanly on top of the puppet (`body_head_anchor` / `body_keypoints` Passport neck dock, automatic full-figure head when no Passport face is assigned, `skin_wash` support, visually verified in `layered_body_verify_v2751.png`, `21 passed` pytest, Munnin `100.0`).
- **`2026-12-26` (`eitri v2.75.0` — Live Midjourney Body Skin Binding on Posable Puppets):** Added real-time Midjourney body skin binding directly onto unified posable `type: "puppet"` characters across Python headless export (`storyboard_stage/__init__.py`, `animatronic_puppet.py`) and live 60fps JS Canvas (`animatronic-stage.js`, `library-browser.js`, `slice.js`): drop any Library Body card or Finder image directly onto a puppet on the canvas (no Shift/modifier key needed), click `Bind` on any `Bodies / Poses` card, or toggle `Midjourney Body` + `Pick / Drag Body ➔` in the Cast inspector while keeping limbs posable and `passport_head_path` / `chest_down_only` intact (`21 passed` pytest, Munnin `100.0`, committed `7ac6afd`, live on Main & Dispatch).
- **`2026-12-26` (`eve v1.197.0`, `eitri v2.74.0` — Phase 1 Unified Anatomical Puppets, `05 Storyboards/` Isolation, Hidden Debug Strips, POV/Full-Leg Male & No Clothed Beige-Wash):** Created dedicated `05 Storyboards/` bucket in `ALRA Studio` & `NSFW` (`alra_studio.py`, `alra_covers.py`, `alra_studio_icons.py`, `alra_organizer.py`, `media_inventory.py`), hid internal `storyboard_layout` / `storyboard_sprites_only` / `openpose` debug strips from Canvas (`pipeline_views.py`, `production_pipeline.py`), enforced POV & non-amputee full-leg `chest_down` male framing (`storyboard_director.py`, `storyboard_director_tables.py`), retired beige `skin_wash` fallback over clothed Midjourney cutouts (`cast_selector.py`), and upgraded Eitri's unified posable `minimal_figure` anatomical puppets (`animatronic_puppet.py`, `animatronic-stage.js`) with 3D-shaded directional skin ramps, sculpted contours, barefoot sculpted feet, `curvy`/`voluptuous`/`chubby`/`obese` builds, and collarless full-leg `chest_down_only` in both Python exports & live JS Canvas (`38` eve + `20` eitri tests passing, Munnin `100.0`).
- **`2026-12-26` (`eve v1.195.7`, `eitri v2.72.2` — UI Bodies & Tone Controls + All-Ethnicity LUSTIFY Cutouts):** Fixed `eitri` Storyboard Stage UI `cutoutCount` badge bug, added `Bodies ➔` / `Browse Bodies ➔` shortcuts in `Cast`, kept `SKIN_TONES` + custom hue picker always accessible on cutouts, raised JS Skin-Wash mist threshold, and restarted `/Applications/eitri.app` + `studio_server.py` on Main & Dispatch while retaining all `3,402` legacy cutouts. Added 4 Apple-Vision-isolated `LUSTIFY!` ethnicity nudes (`Black`, `East Asian`, `Blonde`, `Redhead` -> `7` private cutouts), matched them cleanly in `cast_selector.py`, fixed 3-women plural ethnicity spawning in `storyboard_director.py`, and re-rendered boards cleanly.

- **`2026-12-26` (`eve v1.195.6`, `eitri v2.72.1` — Dispatch Cutout Discovery, Storyboard Routing/Casting & Stage Gate Fixes):** Synced `3,402` Midjourney packs (`12,900` items) to Dispatch and updated `eitri` `illustrated_library.py` `DEFAULT_INBOX_DIR` to `Path.home() / "Desktop" / "eitri-stage-inbox"`. Fixed Eve's plural `"storyboards"` routing (`media_prompt.py`, `loop_recovery.py`, `routing_guide.py`), filtered ghost/turnaround blobs and female-bikini male mismatches while integrating private `LUSTIFY!` NSFW cutouts (`~/.eve/cast_vault/peach` + `NSFW/Cast_Vault/_nsfw_cutouts`, incl. bare-chest `chest_down` Latino male and reclining/kneeling females), improved multi-subject extraction + scene-setting rules + vector-prop stripping over real room plates (`storyboard_director.py`), mirrored `panel_paths` & `sprites_only_paths` cleanly into `NSFW/` (`production_pipeline.py`), fixed `reject_and_redo_stage` secondary `storyboard_*` cleanup + selective gate honoring for `0% Auto` / `50% Hybrid` (`pipeline_controls.py`, `pipeline_runner.py`), and generated `10` verified NSFW storyboards under `/Volumes/Extreme SSD/NSFW/_10_storyboards/`.

- **`2026-12-25` (`eve v1.195.2` — Audio `OSStatus 2003334207`, Peach Feedback Routing, User-Recap Strip & Talking-Is-Doing):** Validated downloaded/local audio magic bytes and evicted poisoned `dl_*` cache entries (`EveAudioMessagePlayer.swift`, `EveVoiceController.swift`, `EveClient+RemoteBridge.swift`), added dictation teardown + LinearPCM fallback in `EveVoiceNoteRecorder.swift` plus error dismiss in `EveIOSChatView.swift`, routed Peach/NSFW feedback to `nsfw` memory & `work_playbooks_peach.jsonl` (`EveClient+Tournament.swift`, `slices/model_arena/__init__.py`), extended `strip_leading_recap` to strip user-prompt recaps, added `NSFW_TALK_VS_ACTION_SCOLD_RE` + `talking IS doing` rules (`lang_guard.py`, `local_router.py`, `shared/config.py`), rebuilt `/Applications/Eve.app`, installed updated `EveIOSApp` on iPhone, synced Dispatch, and persisted the NSFW voice-note feedback directly.
- **`2026-12-25` (`eve v1.195.0`, `agy-eve-bridge` — 2-Way Bridge Repair):** Fixed `agy-eve-bridge` MCP route timeouts (`200s` on chat/tool/permission routes), offloaded blocking `EveBridgeClient` calls via `asyncio.to_thread` so concurrent bridge health/ACP calls never stall, added self-healing `AgyACPClient` respawn on RPC timeout and `/decide` error guards (`10 passed` pytest, LaunchAgent restarted live), eliminated `[Message from Antigravity]` echo-loop ping-pongs in `eve` (`agy_recovery.py`, `routing_guide.py`), and wired Dispatch SSH-relay probing into `slices/agy_bridge/__init__.py` `health_check()`.
- **`2026-12-25` (`eve v1.193.0`, `eitri v2.71.0` — Halo-Free Nude Wash Cutouts & Private NSFW Male Chest-Down Rule):** Upgraded `eitri` `_apply_mannequin_skin_wash` + JS `getSkinWashedImage` to 4-band multi-albedo Retinex normalization + seam dampening + 3D silhouette cylinder shading so clothed cutouts become clean unified nude mannequins, exposed `Nude Wash` + `Chest Down` on all character cutouts, and enforced `chest_down_only` / male-head omission across `eitri` (`storyboard_stage/__init__.py`, `collision_and_promote.py`, `animatronic_puppet.py`, `slice.js`) and `eve` (`storyboard_director.py`, `production_pipeline.py`, `media_specs.py`) for private NSFW lanes (`SFW` male heads untouched). Also expanded Wave 3 `PROMPT_CHECKLIST.html` to `37` prompts (adding Voluptuous Goddess big-hips/strong-legs & Midjourney-clean athletic/overhead POV workarounds).
- **`2026-12-25` (`eve v1.192.0`, `eitri v2.70.0` — Wave 3 Multi-Angle/Body-Builds/Witchcraft Prompts, Multi-Axis Kitbash & Style Fallback):** Upgraded `slicer.py` (`v2.6.0`) to tag `theme`, `build` (`slim`..`heavy`), `species` (plus `creatures/` & `*__heads`), `angle` (`2×2` turnarounds), and `posture`; replaced `PROMPT_CHECKLIST.html` with `31` Wave 3 multi-angle glamour, elevation, heavier-build, witchcraft/familiar, reverse-room, and creature-head prompts; upgraded `eitri` `library-browser.js` + `slice.js` (`creatures` & theme chips, multi-axis search, 24/page pagination, Passport character-cutout target, `· Proxy` badge); added unified `search_assets` + 4-tier `resolve_kitbash_actor` (exact → cross-species/theme kitbash + species fur `skin_wash` → bidirectional `photoreal ↔ comic` fallback) in `eve` `shared/cast_selector.py` & `storyboard_director.py`.
- **`2026-12-25` (Antigravity + Eve Parity & `.agents/` Workflows, `eve v1.191.0`):** Added `ALRA-core/.agents/` (`rules/alra-ecosystem.md`, `skills/alra-venture-shipping/`, `skills/alra-sunday-review/`, `workflows/ecosystem_audit.py`), added `eve/.agents/` (`hooks.json` Stop QA gate, `rules/eve-workflow.md`, `skills/eve-dispatch-sync/`), and shipped additive Eve parity (`eve_agents_skill_list` / `eve_agents_skill_read` + optional parallel `fanout_loop`) so `ALRA`, `Eve`, and `Antigravity` share skills and workflows seamlessly.
- **`2026-12-25` (`eve v1.191.2`, `eitri v2.69.3` — Deterministic Mannequin Skin-Wash & Expanded Activewear Prompt Checklist):** Added luminance-preserving bimodal Skin-Wash + hue shift (`_apply_mannequin_skin_wash` in `eitri` `storyboard_stage/__init__.py` + `getSkinWashedImage` and `Skin Wash` shade swatches in `slice.js`) so activewear bodies deterministically recolor into shaded skin tones beneath swapped faces; auto-wired `skin_wash` + face `sampled_skin_hex` sync in `eve` `storyboard_director.py`; expanded `PROMPT_CHECKLIST.html` to `43` non-trigger activewear/pose prompts.
- **`2026-12-25` (`eve v1.191.1`, `eitri v2.69.2` — Modular Headless-Body & Swappable-Face Cutouts):** Upgraded `Desktop/eitri-stage-inbox/_vision_helpers.py` & `slicer.py` (`v2.5.0`) to deterministically split heads off body/pose cutouts (`*_headless.png` + reusable `*_head.png` under `faces/<pack>__heads/`) and trim portrait collars (`*_head_only.png`); wired `eitri` `illustrated_library.py`, `storyboard_stage/__init__.py`, `slice.js`, and `library-browser.js` plus `eve` `cast_selector.py` and `storyboard_director.py` for automatic headless-body + swapped-face compositing.
- **`2026-12-25` (`eve v1.190.1`, `eitri v2.69.1` — Cutout Body/Pose OpenPose Mapping, Wardrobe/Furniture Auto-Select & Interactive Prompt Checklist):** Preserved cutout COCO-18 keypoints, `role`, `sub_role`, and dimensions in `eitri` `normalize_shots` + `export_openpose_action`; wired `eve` `cast_selector.py`, `storyboard_director.py`, `production_pipeline.py`, and `creative_seidr.py` to auto-select incoming `poses`, `wardrobe_refs`, and `furniture`/`fg_` overlays and count `image` character stamps as staged actors; added `PROMPT_CHECKLIST.html` (27 interactive prompts, `localStorage` + JSON export/import) in `Desktop/eitri-stage-inbox/`.
- **`2026-12-25` (`eve v1.190.0`, `eitri v2.69.0` — Clean Puppets, Photoreal Cutout Inbox, Creative SEIDR & Contextual Canvas Review):** Added `minimal_figure` puppets (removing phantom skirt bleed), non-twin Midjourney face pack auto-casting (`shared/cast_selector.py`), upgraded `Desktop/eitri-stage-inbox/slicer.py` (`v2.4.0`) + Apple Vision cutout & COCO-18 OpenPose extraction for bodies/poses/props/tools/vehicles/furniture + `PHOTOREALISTIC_PROMPTS.md`, deterministic split-screen seam QC (`shared/visual_seam_qc.py`), Creative SEIDR scene contract + Error/Warning QC (`shared/creative_seidr.py`), photorealistic storyboard `ref`+OpenPose RunPod blending, and cascading Prerequisite Context + SEIDR checklist UI in `CanvasInspectorView.swift` & `ApprovalBannerView.swift`.
- **`2026-12-25` (RunPod Anime Stack `NoobAI-XL v1.1` · `eve v1.194.0` · `eitri v2.72.0`):** Installed `NoobAI-XL-v1.1.safetensors` (`6.7 GB`) on RunPod volume `jx5dj4zo7q`, wired `"anime"` + SFW/NSFW routing + 2D prompt compilation + Wan 2.2 anime I2V + Guide/Roster parity across `eitri`, `eve`, and Dispatch.
- **`2026-12-25` (3-Layer Git & Fresh-Chat Handoff Architecture):** Created private Git-backed core context repo `ALRA-core/` (holding Master `README_AI_HANDOFF.md` symlinked at workspace root, `NOW.md`, `DECISIONS.md`, and `strategy/alra_v5_0` + `alra_v4_0` symlinked back to Desktop), secured `env-vars-copy.txt` at `~/.eve/env-vars-copy.txt` (`0600`), committed repo-level `README_AI_HANDOFF.md` files across clean repos, and initialized clean `.git` tracking for standalone tools & ventures.
- **`2026-12-25` (Scratch Consolidation into `Advanced Vibe Coding/`):** Consolidated all standalone projects and source repos out of `~/.gemini/antigravity/scratch/` into `/Users/Main/projects/Advanced Vibe Coding/` (`seidr` merged with `swift-spec-runner` `1ec5ab7` + repointed `~/.local/bin/seidr` + kept `scratch/swift-spec-runner` symlink solely for `Hovering/Package.swift`; plus `seo-auditor`, `rain-mask-generator`, `mac-cleanup-advisor`, `kokoro-lite`, `eve-kokoro`, and `eitri_all_creations_showcase`), gave every moved folder a `README_AI_HANDOFF.md`, and hardened `~/.gemini/GEMINI.md` + `project-recap` so zero future recaps or programs are saved under `~/.gemini/`.
- **`2026-12-25` (`LOPTR` Wing Hierarchy Fix):** Clarified across `alra_v5_0/` and project handoff docs that **`Trickster`** (Fiction Wing) and **`Loopean`** (Non-Fiction / Video Essays Wing) are both absorbed under **`LOPTR`** as **separate wings of the same studio** (hierarchy preserved, never merged), distinct from parked `v4.0` energy brands (`Amperion` / `v4.0 Chros`).
- **`2026-12-25` (All Projects Rollout):** Created per-project `README_AI_HANDOFF.md` files across all 17 non-archived folders under `/Users/Main/projects/Advanced Vibe Coding/` (`eve`, `eitri`, `Hovering`, `Hovering-Site`, `grimnir`, `huginn-munnin`, `seidr`, `agy-eve-bridge`, `founder-glue`, `ALRA`, `LOPTR.co`, `MOGGY.studio`, `universal-web-crawler`, `video-games`, plus parked/rename pointers in `CHROS.co`, `Trickster.co`, `loopean-relay`).
- **`2026-12-25` (`Hovering 1.0.8` · Global `GEMINI.md` + `project-recap` skill):** Corrected `Deck by loptr` rename to **`Hovering`** (`/Users/Main/projects/Advanced Vibe Coding/Hovering/`, `ac92a3b` / `1.0.8`), added Project Renames & Legacy Aliases table, generalized `eve-project-recap` into universal **`project-recap`** skill (`~/.gemini/config/skills/project-recap/SKILL.md`), and added the global Living Project Recap & Handoff Rule to `~/.gemini/GEMINI.md` across all projects.
- **`2026-12-25` (`eve v1.189.0`, `eitri v2.68.0`, `ALRA v5.0`):** Created `README_AI_HANDOFF.md` capturing entity/venture structure (`ALRA`, `EVE`, `LOPTR`, `MOGGY`, `OYELO`, `PODIO`, `MONDAY`, `FRIDAY`, `NSFW`), dual-host/RunPod inventory, Huginn/Munnin/SEIDR rules, Canvas/Hybrid gates, 1h NSFW purge, mobile Camera/Photos/Files upload UX, and Peach Mode conversational photo routing fixes (`v1.188–v1.189`).
