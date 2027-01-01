# Eve & ALRA v5.0 — Complete Tool, Node & Program Inventory

> **Generated:** `2026-12-31` · **Authoritative Source:** `eve/shared/registry.py` + `eitri/slices/` + `ALRA-core/strategy/alra_v5_0/` + `ALRA-core/README_AI_HANDOFF.md`
> **Totals:** **225** registered Eve tools across **25** slices (**221** LLM-exposed, **4** internal/admin-excluded) · **23** Eitri creative studios (**216+** studio actions reachable via `eve_eitri_run`) · **0** active saved workflows on Dispatch (`~/.eve/workflows` not created yet) · **17** verified gaps (**8** core pipeline + **9** venture/platform additions + **1** optional public Cloudflare Worker/D1/R2 backend).

---

## 1. Tools vs. AI Skills vs. Background Workflow Nodes

| Concept | What It Actually Is | Runs AI? | Role in Eve |
|---|---|---|---|
| **Tool** (`225` registered) | Deterministic Python / HTTP / CLI function (e.g., `eve_web_interact`, `eve_eitri_tts`, `eve_backup_sync`) | **No** (except `eve_llm_generate` / `eve_eitri_openrouter_image` / `eve_arena_duel`) | Building-block actions. Already scripts—do **not** rewrite them into new scripts. |
| **AI Skill** (`eve_skill_*`, `.agents/skills/`) | Markdown SOP / instruction sheet (`SKILL.md`) | **Read by AI** | Teaches an AI how to think or behave for a task; not an executable program. |
| **Background Workflow Node** (`slices/workflows/`) | A step inside a scheduled pipeline (`Step A -> Step B -> Step C`) that calls tools directly | **No** (only wakes AI for a single `llm_synthesize` / `composite_summarize` node) | Replaces Eve's chat brain as the micromanager so 5 projects run automatically on Dispatch (`$0`) without clogging chat or Kokoro audio. |

---

## 2. ALRA v5.0 Venture-to-Tool Coverage & Gaps

| Desk / Venture (ALRA v5.0) | Monthly / Weekly Target | Tools Already Owned | Missing Gaps to Fill |
|---|---|---|---|
| **OYELO** (Free AI Audio News) | `4h/wk` · `12` podcast editions/mo | `fetch_rss`, `cluster_stories_by_outlet`, `kokoro_tts`, `podcast_stitch`, `publish_and_rotate`, `eve_web_interact` (`mimir`), `eve_stock_pick`, Eitri `web_studio.news_podcast_player`, `dist.podcast_rss` | **Core:** `mimir_scrape` node, `composite_summarize` (attribution + separate SEO summary), `web_publish` (`cf`), live RSS/cdn upload, `health_verify` · **New:** Podcast Queue + `"Read original ->"` web player upgrade, CC0 Commons importer + emotion tagger (`Stock_Library` is currently empty), controllable Spanish TTS + pitch control, iOS + Android release/OTA sync |
| **Campeona** (`callisto`, legacy `PODIO`, Women's Sports) | `4h/wk` · `6` episodes/mo | Same RSS/Mimir/Kokoro/Eitri stack + `eve_web_search` | Everything above + **Live non-spoken sports scoreboard/results scraper & diff API** + **Athlete biography deep-research pipeline** |
| **MOGGY** (Slow Living, Sleep Audio, Print) | `4h/wk` · `4` releases/mo | `eve_eitri_run` (`soundscape.*`, `lofi.*`, `vision.composite`, `vision.window_rain`, `vision.fast_8h`, `cutout.remove_background` BiRefNet, `newsletter.*`, `dist.youtube_pack`) | Live YouTube/social uploaders, `analytics_ingest`, **E-commerce / physical merch & affiliate/sponsorship tracker** (sleep masks, healthy brands) |
| **LOPTR** (`Trickster` fiction + `Loopean` essays + `Hovering` lab tools) | `10h/wk` · `4` public demos/videos/builds/mo | `eve_eitri_run` (23 studios incl. `games`, `writing`, `press`, `storyboard_stage`, `code_forge`, `release_kit`), `eve_game_produce`, `eve_longform_series`, `eve_deconstruct`, `eve_seidr_verify`, `eve_munnin_verify` | Public YouTube/itch.io/web uploader, `eve_seo_audit` (`SEO Lens`), `health_verify`, **Fighting-game frame/hitbox/caricature template** + **Hovering open-weights packaging/licensing/monetization ops** |
| **EVE** (Companion & Infra) | `4h/wk` · `4` reliability releases/mo | `model_arena`, `calibration_runs`, `watchdog`, `tasks_schedules`, `workflows`, `cloudflare_backup` | Gemini SFW-backup fix (`offload_mode="auto"` + persistent `peach_mode`), Cloud Token Spend Ledger |
| **FRIDAY** (Personal Health, Edge, Local Finance) | `6h/wk` · `16` sessions/mo | `eve_progress_*`, `eve_coo_*`, `eve_memory_*`, `eve_reminders_*`, `eve_calendar_*` | **Apple Health / workout importer & local-only SQLite personal finance tracker** |
| **MONDAY** (Walled Employer Desk — Figma) | High-bar execution | Isolated Desk (`nsfw_allowed=False`, `drafts_only`) + `Hovering Vault` | Strictly walled from ALRA—optional **internal-tool/product mastery & ROI checklist** (`progress_tracker` local-only) |
| **NSFW** (Air-Gapped Private Realm) | Private only | Local `josiefied-qwen2.5-7b-abliterated-v2` + RunPod `Qwen3-32B-abliterated` / `LUSTIFY!` + `/NSFW/` | Persist `peach_mode` past 16 turns so NSFW never leaks to Gemini (`🍑`/`☕` remain sole triggers) |

---

## 3. What Eitri (`23` Studios) Already Covers vs. The **17** Genuine Gaps

### Already Covered Inside Eitri (Do NOT Rebuild From Scratch)
- **MOGGY hybrid AI + real cat compositing & 8h rain/sleep video:** `rain_optics` (**Layer Studio**: `vision.sky_rain`, `vision.window_rain`, `vision.prep_greenscreen_room`, `vision.composite`, `vision.fast_8h`, `vision.seamless_loop`, `vision.sleep_dim`), `image_cutout` (`cutout.remove_background` with Apple Vision / BiRefNet fur matting, `cutout.remove_video_background`), `cinematic_soundscapes` (`soundscape.storm_and_waves`, `soundscape.sleep_master`, `soundscape.binaural_3d`), `distribution` (`dist.youtube_pack`).
- **Audio-first player scaffold & local archive:** `eve/slices/workflows/nodes_media.py` (`fetch_rss`, `cluster_stories_by_outlet`, `node_llm_synthesize`, `node_kokoro_tts`, `node_podcast_stitch`, `node_publish_and_rotate`) + Eitri `web_studio.news_podcast_player` + `dist.podcast_rss` + `eve_stock_pick`.
- **LOPTR books, comics, movies & starter games:** `storyboard_stage` (29 actions), `writing` (11), `press` (`press.epub`, `press.book_bindery`, `press.illustrated_layout`), `games` (18 actions incl. `game.sprite_forge`, `game.level_architect`, HTML5 + Godot 4 export), `release.game_bundle`.
- **Spanish speech partial options already installed:** `eve-kokoro` currently bundles only `bf_emma` + `ef_emma` (hardcoded in `eve_kokoro.py` with no pitch control), and `Chatterbox Turbo` (`speech.synthesize_expressive`) is English-only — **but** Eitri's `speech.synthesize` already supports `engine="edge_neural"` (Microsoft Edge Neural voices such as `es-MX-*Neural` / `es-ES-*Neural`, plus 2-voice dialogue and `rate_wpm`).

### The 8 Core Pipeline Gaps (Infrastructure)

| # | Proposed Tool / Addition | Where It Lives | Purpose |
|---|---|---|---|
| **1** | `mimir_scrape` workflow node | `eve/slices/workflows/nodes_media.py` | Calls Dispatch `Mimir` (`:8797`) for JS sites + SHA-256 content hash skip (`$0` when unchanged). |
| **2** | `composite_summarize` workflow node | `eve/slices/workflows/nodes_media.py` | Multi-site synthesis routed to Gemini SFW backup, preserving source outlet names + exact URLs (`"Read original ->"`) and splitting backend-only SEO summary from spoken script. |
| **3** | `web_publish` (`cf` CLI / API push) | `eve/slices/publish_bridge/` (or `workflows`) | Pushes finished HTML/JSON/assets to live Cloudflare Pages/Workers/D1/R2 or REST/webhook endpoints. |
| **4** | `distribution` **live API uploaders** | `eve/slices/distribution/` | Today `dist.youtube_pack` & `dist.podcast_rss` only write local JSON/XML files; needs actual YouTube Data API, Podcast R2/CDN XML push, social, and Substack uploaders (behind `approval_gate`). |
| **5** | `health_verify` workflow node | `eve/slices/workflows/nodes_media.py` + Main SSH | Loads live web routes in Mimir (`HTTP 200`, `console_errors == []`, audio `<audio>` check), probes mobile APIs, and triggers build/test checks. |
| **6** | `eve_seo_audit` bridge | `eve/slices/seo_bridge/` -> [`seo-auditor/`](file:///Users/Main/projects/Advanced%20Vibe%20Coding/seo-auditor) | Connects your existing `SEO Lens` app to Eve for pre/post-publish metadata, link, and sitemap checks. |
| **7** | `analytics_ingest` tool | `eve/slices/progress_tracker/` + Eitri `intelligence` | Pulls real public reach (Cloudflare Analytics, podcast downloads, YouTube views, newsletter opens) into `progress.db` & `intel.ingest_metrics`. |
| **8** | Cloud Token & Spend Ledger | `eve/shared/external_cost_ledger.py` | Tracks Gemini & OpenRouter token counts and estimated USD alongside RunPod spend. |

### The 9 Venture & Platform Gaps (Discovered From Venture Walkthrough)

| # | Missing Tool / Capability | Ventures Unblocked | Gap Details |
|---|---|---|---|
| **9** | **Audio-First Web Player + Attribution Upgrade** | `OYELO`, `Campeona` | Upgrade `web_studio.news_podcast_player` & `node_publish_and_rotate` for: single-story play vs. continuous **Podcast Mode queue**, clickable per-story source links (`"Reported by X, Y — Read full article ->"`), and backend-only SEO summary (`<meta>`/JSON-LD hidden from minimal audio UI). |
| **10** | **Commons Media Importer & Emotion Tagger** | `OYELO`, `Campeona`, `LOPTR` | `/Volumes/Extreme SSD/ALRA Studio/Stock_Library/stock_index.json` is currently empty (`34` bytes) and `stock_library.py` only reads folder/filename/EXIF words. Needs CC0/Wikimedia/Pexels fetcher + structured `subject`, `emotion` (`upset`, `surprised`, `happy`, `serious`, `celebrating`), `situation`, and attribution metadata. |
| **11** | **Spanish Voice Variety & Pitch/Formant Control** | `OYELO`, `Campeona`, `MOGGY` | Add `pitch_semitones` (`ffmpeg`/`rubberband`), expose `edge_neural` Spanish voices (`es-MX` / `es-ES`) directly inside `kokoro_tts` workflow nodes, and/or add multi-voice Spanish Kokoro weights (`ef_dora`, `em_alex`) or open-weights multilingual TTS. |
| **12** | **Cross-Platform Mobile Build, Store & OTA Push (iOS + Android)** | `OYELO`, `Campeona`, `Hovering` | Eitri `mobile_ios` only runs macOS `swiftc` simulator previews (`swift.emulate`). Missing: **Android Gradle/Play Console pipeline**, **Xcode/TestFlight/App Store Connect upload**, and **shared JSON/audio OTA sync API** so mobile apps refresh daily without rebuilding binaries. |
| **13** | **Live Sports Data & Non-Spoken Scoreboard Sync** | `Campeona` | Fast structured scores/fixtures/standings API & Mimir scraper + diff-only JSON feed for non-spoken live scoreboard blocks (RSS alone is too slow/unstructured). |
| **14** | **Athlete Biography Deep-Research Node** | `Campeona` | Automated multi-source discovery -> timeline/fact extraction -> citation-verified long-form podcast episode prep (`writing` + `dist.podcast_rss`) spotlighting rising women athletes. |
| **15** | **E-Commerce, Merch, Affiliate & Sponsor Ops** | `MOGGY`, `ALRA`, `LOPTR` | Storefront/product catalog & SKU/supplier tracker (e.g., luxury sleep masks), affiliate/sponsorship link + FTC disclosure manager, and revenue/payout ingest (Shopify/Stripe/Gumroad). |
| **16** | **2D Fighter Template & Hovering Open-Weights Packaging** | `LOPTR`, `Hovering Lab` | **LOPTR game:** 2D side-view fighting-game frame-data / hitbox-hurtbox / character-select state machine & caricature sprite-sheet pipeline (`games` slice). **Hovering Lab:** license/telemetry-free open-weights model/app packager + Gumroad/Stripe/Sponsor monetization funnel without selling consulting hours. |
| **17** | **`FRIDAY` Health/Finance Import & `MONDAY` Mastery Tracker** | `FRIDAY`, `MONDAY` | `FRIDAY`: Apple Health/workout export importer + SQLite-local personal finance ingest (not just manual chat logs). `MONDAY` (strictly walled from ALRA): internal Figma product/tool runbooks & non-sensitive automation-hours ROI log. |
| **Optional** | Shared Public Content/Podcast Backend | `OYELO`, `Campeona`, `MOGGY` | Separate Cloudflare Worker + D1 + R2 repo serving public web/podcast/scoreboard/mobile APIs so private Dispatch (`100.112.181.103`) never handles public traffic directly. |

---

## 4. All 225 Registered Eve Tools (by Vertical Slice)

Legend: `[BG-WORKFLOW]` = top candidate to wire directly into automated background DAG nodes · `[HUMAN-GATE]` = outbound/destructive action that stays approval-gated · `[INTERNAL]` = excluded from LLM tool lists.

### `agy_bridge` (9 tools)

| Tool | Mode | Description |
|---|---|---|
| `eve_agy_status` | `[ON-DEMAND]` | Read-only check of the Antigravity bridge (`agy-eve-bridge`), active conversation, and pending permission count. |
| `eve_agy_conversations_list` | `[ON-DEMAND]` | List recent Antigravity conversations (read-only). |
| `eve_agy_models` | `[ON-DEMAND]` | List available Antigravity models from agy-eve-bridge (read-only). |
| `eve_agy_usage` | `[ON-DEMAND]` | Check Antigravity account weekly and 5-hour quota usage (read-only). |
| `eve_agy_request_message` | `[HUMAN-GATE]` | Request explicit user permission for Eve to pass a message or task to Antigravity. Queues an Approval Card and NEVER executes without user approval. |
| `eve_agy_request_open_conversation` | `[HUMAN-GATE]` | Request explicit user permission for Eve to open an existing Antigravity conversation or start a new one. NEVER opens or runs without user approval. |
| `eve_agy_execute_approved` | `[INTERNAL]` | Internal approval-callback tool executed ONLY after a user clicks Approve on an Antigravity bridge approval card. |
| `eve_agy_deny_pending` | `[INTERNAL]` | Internal approval-callback tool executed ONLY when a user clicks Dismiss on an Antigravity bridge approval card. |
| `eve_agy_direct_command` | `[INTERNAL]` | Internal user-direct /agy slash command relay (never exposed to autonomous LLM tool loops). |

### `calibration_runs` (6 tools)

| Tool | Mode | Description |
|---|---|---|
| `eve_calibration_status` | `[ON-DEMAND]` | Inspect Calibration Runs scorecards across all SFW & Peach output types, pending 👍/👎 review queue, Main Do Not Disturb gate, and >=85% graduation status. |
| `eve_calibration_tick` | `[BG-WORKFLOW]` | Run an idle-aware automatic Calibration Run tick when due. |
| `eve_calibration_configure` | `[ON-DEMAND]` | Configure Automatic vs Manual Calibration Runs, enabled categories, or Main idle threshold. |
| `eve_calibration_run` | `[ON-DEMAND]` | Run a Manual or Automatic Calibration Run (runs on Main even when active if Main DND is OFF; pauses heavy Main tracks when Main DND is ON). |
| `eve_calibration_rate_item` | `[ON-DEMAND]` | Approve (👍) or reject (👎 with required reason note) a single Calibration Run output item, triggering VLM diagnosis and updating graduation metrics. |
| `eve_calibration_lookback` | `[ON-DEMAND]` | Audit already-generated outputs in prompt_trace_ledger.jsonl over a lookback window (`24h`, `7d`, `30d`, `unrated`) via Vision/ffmpeg & script spec checks without generating new media. |

### `cloudflare_backup` (6 tools)

| Tool | Mode | Description |
|---|---|---|
| `eve_backup_status` | `[ON-DEMAND]` | Inspect Cloudflare R2 CLI authentication (`cf` preferred without Wrangler config), rclone crypt status, target bucket, and last SHA-256 sync state. |
| `eve_backup_sync` | `[BG-WORKFLOW]` | Upload finished SFW deliverables from Extreme SSD ALRA Studio to Cloudflare R2 (`finished_only=true` default keeps prep assets on SSD; set `finished_only=false` only for explicit full backup). |
| `eve_backup_prune_prep` | `[BG-WORKFLOW]` | Delete prep/project/stock/work/staging objects from Cloudflare R2 so R2 holds ONLY finished SFW deliverables (prep stays on SSD). |
| `eve_backup_archive_finished` | `[BG-WORKFLOW]` | Archive finished SFW renders older than `min_age_days` (or explicit paths) to Cloudflare R2 with SHA-256 verification and optional `prune_local` to free SSD space. |
| `eve_backup_restore` | `[ON-DEMAND]` | Restore a file key from Cloudflare R2 safely inside Deck-Workspace or dest_dir. |
| `eve_backup_purge_nsfw` | `[BG-WORKFLOW]` | Purge any accidentally uploaded NSFW/Peach plaintext objects from the standard R2 backup bucket and manifest. |

### `council_fork` (3 tools)

| Tool | Mode | Description |
|---|---|---|
| `eve_shadow_fork` | `[ON-DEMAND]` | Explore N competing solution hypotheses in parallel temperatures/perspectives and synthesize the best answer. |
| `eve_persona_consensus` | `[ON-DEMAND]` | Convene Architect, Security Sentinel, Studio Producer, and Devil's Advocate to vote on a decision. |
| `eve_swarm_dag` | `[ON-DEMAND]` | Execute a dependency-ordered list of step nodes (LLM prompts or tool calls) with `{{step_id}}` handoff. |

### `desktop_assistant` (9 tools)

| Tool | Mode | Description |
|---|---|---|
| `eve_mail_search` | `[ON-DEMAND]` | Search recent Apple Mail messages by sender, subject, or keyword (read-only). |
| `eve_mail_send` | `[HUMAN-GATE]` | Send or queue a Desk-gated email via Apple Mail (outbound business/NSFW safety enforced by active Desk). |
| `eve_calendar_list` | `[ON-DEMAND]` | List upcoming events from macOS Calendar over the next N days. |
| `eve_calendar_create` | `[HUMAN-GATE]` | Create an event in macOS Calendar (requires Approval Card when external attendees are invited). |
| `eve_reminders_list` | `[ON-DEMAND]` | List incomplete macOS Reminders from a list or all lists. |
| `eve_reminders_create` | `[ON-DEMAND]` | Create a new macOS Reminder item. |
| `eve_clipboard_read` | `[ON-DEMAND]` | Read plain text from the macOS pasteboard (`pbpaste`). |
| `eve_screen_capture` | `[ON-DEMAND]` | Capture the macOS display (or target app window) to PNG, extract Apple Vision OCR text (secret-redacted), and optionally analyze visual layout. |
| `eve_open_app_or_url` | `[ON-DEMAND]` | Open a macOS application by name or an authorized public URL in the default browser (Air-Gap & SSRF checked). |

### `eitri_bridge` (18 tools)

| Tool | Mode | Description |
|---|---|---|
| `eve_eitri_run` | `[BG-WORKFLOW]` | Run any of Eitri's 23 studios (216 actions) via action_id (sync or async_job=true). Covers `03 Layer Studio` (`vision.import_cmproj`, `vision.layer_recipe`), `21 Distribution` (`dist.youtube_pack`, `dist.podcast_rss`, `dist.release_queue`), `22 Localization` (`loc.translate_script`, `loc.srt_ass_captions`, `loc.ip_glossary`), `23 Intelligence` (`intel.ingest_metrics`, `intel.scorecard`, `intel.tune_recipe`), `storyboard.*` (`stage_scene`, `list_3d_models`, `render_25d_blender`, `get_live_stage`), `soundscape.*`, `writing.*`, `code.*`, `newsletter.*`, `web_studio.*`, `app_studio.*`. NEVER use eve_eitri_run for `video.animate_i2v` or `image.generate_*` (use `eve_eitri_generate_video` / `eve_eitri_openrouter_image`). PREFERRED FREE OFFLINE DEFAULT ($0, zero API key): `lofi.render_score`. NEVER use 'lofi.render_audio_api' unless explicit. |
| `eve_eitri_job_status` | `[BG-WORKFLOW]` | Poll an async eitri render job started with `async_job=true`. |
| `eve_eitri_tts` | `[BG-WORKFLOW]` | Synthesize voice narration via eitri speech.synthesize (prefers local Expressive Chatterbox Turbo 8-bit MLX / Kokoro in auto mode, or explicit engine='chatterbox_turbo'\|'kokoro'\|'edge_neural'\|'offline'). |
| `eve_eitri_openrouter_image` | `[BG-WORKFLOW]` | Generate a still/concept image (or localized masked inpaint edit when `mask_image` + `input_path` are passed) using your selected Image model and Eitri's Media Spec compiler. |
| `eve_eitri_generate_video` | `[BG-WORKFLOW]` | Generate video via Eitri: ALWAYS defaults to `video.animate_i2v` (RunPod Wan 2.2 14B primary when configured, Main SSD fallback) and automatically chains Script -> Storyboard -> Keyframe Stills (`LUSTIFY! v7` / `FLUX.1-dev` / `NoobAI-XL v1.1` for 2D anime) -> Wan 2.2 -> Audio + optional LatentSync 1.5 lip-sync (`dialogue_text` or `lipsync: true`). Pass `sequence_prompts` (or multi-beat prompt with `duration: 10`) to chain shots into a 10s master. |
| `eve_cast_manage` | `[ON-DEMAND]` | Save, list, inspect, or generate multi-pose/angle consistent 2D Cast_Vault packs OR customized rigged Blender/MPFB2 3D characters (`op='generate_3d'` via `storyboard.generate_blender_character`, choosing `save_to_cast=true` vs scene-only transient `push_live=true`). |
| `eve_midjourney_process` | `[ON-DEMAND]` | Batch-process Midjourney renders from `/Volumes/Extreme SSD/ALRA Studio/Midjourney_Drop` (isolate subjects with Apple Vision, trim alpha margins, pair 2-layer vehicle/furniture overlays) and install them permanently into Eitri_Asset_Pack. |
| `eve_eitri_package` | `[BG-WORKFLOW]` | Export a Track B conditioning package (.zip) for Midjourney, Runway, or ElevenLabs. |
| `eve_eitri_browser_handoff` | `[ON-DEMAND]` | Forward sanitized browser URL, text, or captured image directly into Eitri's browser inbox for a target studio. |
| `eve_eitri_catalog` | `[ON-DEMAND]` | List all live Eitri creative actions (17 slices incl. Z-Image-Turbo, LUSTIFY OpenPose, Auto-Detailer, BiRefNet matting, LTX-2.3 MLX, Demucs stems, Matchering, Storyboard collision check & LUTs), filter by domain/category, or inspect exact parameter schema for one action_id. |
| `eve_media_inspect` | `[ON-DEMAND]` | Inspect how a generated video, image, or audio file was created: exact prompt_sent, Eitri MEDIA_SPEC sheet, provider/model, audio_source, and ffprobe stream telemetry (or list recent generated media). |
| `eve_production_mode` | `[ON-DEMAND]` | Inspect or update Eve's per-stage studio co-creation modes (manual_only\|hybrid\|human_assisted\|eve_lead, preserve_user_script=true). |
| `eve_game_produce` | `[ON-DEMAND]` | Produce a video game through Eitri's staged prerequisite pipeline: GDD/Script -> Storyboard -> Visual Assets & Stills -> Cutscene Video -> Adaptive Audio -> Playable Build (gated per stage in human_assisted mode). |
| `eve_pipeline_advance` | `[ON-DEMAND]` | Advance a paused Human-Assisted or Pre-Flight production pipeline (`checkpoints`, `full_auto`, or `bypass_direct`). |
| `eve_deconstruct` | `[ON-DEMAND]` | Universal Deconstruction Mode: break any screenshot, short movie, scene, layered chroma video (moving subjects -> transparent ProRes 4444 .mov), image, audio, or text/HTML into atomic parts, gap assessment, concrete expansion paths forward (e.g. screenshot -> whole movie), and executable Eitri steps. |
| `eve_deconstruct_execute` | `[ON-DEMAND]` | Execute a `<stem>_deconstruct.json` blueprint's forward expansion chain (`cutout_png`, `keyframe_paths`, `moving_cutout_mov`, `audio_wav_path`, `palette_hex`) step-by-step through `shared/production_pipeline.py` in `checkpoints` or `full_auto` mode. |
| `eve_longform_series` | `[ON-DEMAND]` | Long-Form Series Bible & Checkpointed Batch Orchestrator (120-page comics in 10-page batches, 50-page screenplays, multi-chapter books) AND deterministic Human-Locked Eitri Storyboard/Script Handoff. |
| `eve_main_ai` | `[BG-WORKFLOW]` | Run heavy local free AI ($0) on Main Mac Studio (36 GB M4 Max + Extreme SSD) and manage Main/Dispatch processes: action='status' \| 'resource_status' \| 'inspect_processes' \| 'close_unused_apps' \| 'image' (LUSTIFY! v2.0 SDXL) \| 'animate_video' (Wan2.2-TI2V-5B 8-bit MLX real neural motion) \| 'music' (ACE-Step 1.5 vocal/full-band) \| 'enhance_audio' (DeepFilterNet 3) \| 'upscale_image' (Real-ESRGAN) \| 'depth_map' (Depth Anything V2) \| 'interpolate_video' (RIFE 60fps). |

### `grimnir_bridge` (17 tools)

| Tool | Mode | Description |
|---|---|---|
| `eve_meta_read` | `[ON-DEMAND]` | Read rich file/directory metadata safely without modifying anything: EXIF & image dimensions, ffprobe video/audio streams & duration, PDF info, ZIP/EPUB contents, JSON keys, Markdown frontmatter, and bounded previews. |
| `eve_grimnir_scan` | `[BG-WORKFLOW]` | Read-only scan of folders on Main, Dispatch, or both via Grimnir (--read-only --no-cache-write). Supports category='image'\|'document'\|'media'\|'archiveInstaller' to audit messy Desktops or large image folders. |
| `eve_grimnir_search` | `[ON-DEMAND]` | Read-only search of filenames, paths, and extracted text snippets via Grimnir on Main, Dispatch, or both. |
| `eve_grimnir_duplicates` | `[BG-WORKFLOW]` | Read-only detection of exact SHA-256 duplicates, near-duplicate images, and cross-host Main<->Dispatch duplicates via Grimnir. |
| `eve_grimnir_bundle` | `[HUMAN-GATE]` | Blocked in Main read-only mode (use eve_grimnir_propose with action='export_bundle' so the user executes in Grimnir.app). |
| `eve_grimnir_trash_safe` | `[HUMAN-GATE]` | Dry-run preview or human-approval request for TrashGuard (in read-only mode, submit an eve_grimnir_propose action='trash' instead of modifying Main). |
| `eve_grimnir_storage_report` | `[BG-WORKFLOW]` | Read-only audit of disk usage, snapshots, and large directories on Main, Dispatch, or both via Grimnir. |
| `eve_grimnir_resource_report` | `[BG-WORKFLOW]` | Read-only telemetry of live RAM, swap, thermal state, CPU load, adaptive scan throttle, and top memory processes on Main, Dispatch, or both via Grimnir. |
| `eve_grimnir_vault_status` | `[ON-DEMAND]` | Read-only inspection of Grimnir's Preemptive Quarantine Aging Vault (_Quarantined), listing holding items and aged items Primed for Deletion. |
| `eve_grimnir_cleanup_report` | `[ON-DEMAND]` | Read-only report of stale apps, orphaned ~/Library app leftovers, installers, and clutter on Main, Dispatch, or both via Grimnir. |
| `eve_grimnir_orphans` | `[ON-DEMAND]` | Read-only scan of ~/Library for orphaned App Support, Caches, Containers, and Saved State belonging to already-uninstalled apps. |
| `eve_grimnir_similar` | `[ON-DEMAND]` | Read-only clustering of related files, misplaced items, and legacy venture inheritance (Tuneout->MOGGY, Arturito->EVE, Trickster/Loopean->LOPTR, Folio58->OYELO, Callisto/PODIO->Campeona, Amperion/Chros/Pallaya->ALRA) via Grimnir. |
| `eve_grimnir_merge_pdf` | `[HUMAN-GATE]` | Blocked in Main read-only mode (use eve_grimnir_propose with action='merge_pdf' so the user executes in Grimnir.app). |
| `eve_grimnir_propose` | `[HUMAN-GATE]` | Save a read-only analysis recommendation onto Dispatch's proposal inbox (`~/.eve/grimnir_proposals.json`) for the human user to pull, inspect, and execute in Grimnir.app. Never writes to Main. |
| `eve_grimnir_proposals_list` | `[ON-DEMAND]` | List pending/executed/dismissed Grimnir proposals on Dispatch plus the canonical legacy-to-mother venture inheritance table. |
| `eve_grimnir_run_audit` | `[BG-WORKFLOW]` | Run Eve's read-only passive audit across Main and/or Dispatch to populate cleanup, duplicate, Desktop clutter, 30-day Quarantine Vault, and legacy-venture inheritance proposals in Dispatch's inbox. |
| `eve_watchdog_status` | `[BG-WORKFLOW]` | Inspect proactive runtime watchdog metrics (open FDs, RSS leak-slope alerts, scratch bloat, SSH storm counters, and daily idle baseline). |

### `hovering_bridge` (13 tools)

| Tool | Mode | Description |
|---|---|---|
| `eve_hovering_manifest` | `[ON-DEMAND]` | Read Hovering / Hovering Lab's live manifest (panels, presets, Ground Control keys, Vault notes, snippets, window state). |
| `eve_hovering_control` | `[ON-DEMAND]` | Send a native OS/HUD command to Hovering Lab (:8796, target='lab' for Yggdrasil) or Hovering (:8793): mode, openPanel ('yggdrasil'\|'groundControl'\|'vault'\|'snippets'\|'layouts'\|'ocr'\|'speedDial'\|'tasks'), closePanel, tilePreset, buildAround, focusMinutes, awakeMinutes, playSonar, micMuted, privacyCurtain, tuckToDock. |
| `eve_active_window_context` | `[ON-DEMAND]` | Read non-sensitive active macOS app, front window title, active browser URL, or Finder selection. |
| `eve_hovering_vault_list` | `[ON-DEMAND]` | List notes, transcripts, and captures in Hovering Vault (`~/Documents/Hovering-Workspace`). |
| `eve_hovering_vault_read` | `[ON-DEMAND]` | Read a Hovering Vault Markdown/text note by relative path (secrets redacted automatically). |
| `eve_hovering_vault_create` | `[ON-DEMAND]` | Create a brand-new collision-safe Markdown note in Hovering Vault (never overwrites existing notes). |
| `eve_hovering_vault_update` | `[HUMAN-GATE]` | Request human approval to append or replace an existing Hovering Vault note (cannot apply without approval). |
| `eve_hovering_vault_delete` | `[HUMAN-GATE]` | Request human approval to move an existing Hovering Vault note to `.hovering-trash/` (never hard-deletes). |
| `eve_hovering_macro_create` | `[ON-DEMAND]` | Create a new Hovering Ground Control Key or multi-step Macro in an empty slot (blocked from shell/script kinds). |
| `eve_hovering_macro_update` | `[HUMAN-GATE]` | Request human approval to overwrite or clear an occupied Hovering Ground Control slot. |
| `eve_hovering_snippet_create` | `[ON-DEMAND]` | Create a new `;trigger` text expansion snippet in Hovering (`snippets_library.json`). |
| `eve_hovering_snippet_update` | `[HUMAN-GATE]` | Request human approval to update or delete an existing `;trigger` snippet in Hovering. |
| `eve_hovering_addon_manage` | `[ON-DEMAND]` | Inspect, install, uninstall, enable, or disable Hovering Add-Ons (eve-bridge, local-ai, or browser-hub) without touching core Hovering. |

### `imessage_bridge` (4 tools)

| Tool | Mode | Description |
|---|---|---|
| `eve_imessage_status` | `[ON-DEMAND]` | Check Messages.app availability, ~/Library/Messages/chat.db read access (Full Disk Access), and allowlist config. |
| `eve_imessage_configure` | `[ON-DEMAND]` | Configure allowlisted phone numbers/Apple ID emails, optional command prefix, and cursor position for iMessage control. |
| `eve_imessage_poll` | `[ON-DEMAND]` | Poll unread/new inbound iMessages strictly from allowlisted handles and advance last_rowid. |
| `eve_imessage_send` | `[HUMAN-GATE]` | Send an iMessage/SMS (and optional file attachment) to an allowlisted recipient via Messages.app. |

### `mcp_connectors` (5 tools)

| Tool | Mode | Description |
|---|---|---|
| `eve_mcp_register` | `[ON-DEMAND]` | Register or update an external MCP server connector (stdio or http). |
| `eve_mcp_list` | `[ON-DEMAND]` | List configured external MCP server connectors and their SHA-256 pinned schema status. |
| `eve_mcp_sync_pin` | `[ON-DEMAND]` | Introspect tools/list from a registered MCP server and verify or pin its schema SHA-256. |
| `eve_mcp_call` | `[ON-DEMAND]` | Call a tool on a schema-pinned external MCP server (verifying SHA-256 before execution). |
| `eve_mcp_delete` | `[ON-DEMAND]` | Remove a registered external MCP server connector. |

### `memory_bridge` (16 tools)

| Tool | Mode | Description |
|---|---|---|
| `eve_memory_remember` | `[ON-DEMAND]` | Persist a durable user preference, person/project fact, or style rule into $EVE_HOME/about/ and memory.db FTS5. |
| `eve_memory_search` | `[ON-DEMAND]` | Search Eve's persistent FTS5 + Markdown memory across sessions and devices. |
| `eve_memory_forget` | `[ON-DEMAND]` | Delete a memory entry by mem_id or matching substring from both memory.db and about/*.md. |
| `eve_project_context` | `[ON-DEMAND]` | Return one unified cross-tool context view for a project: persistent memory + timeline_master cue segments (0-25s, 25-30s, etc.) + work files. |
| `eve_memory_overview` | `[ON-DEMAND]` | Return all about/*.md docs, recent indexed memories, and pending auto-curated preference proposals. |
| `eve_memory_curate` | `[ON-DEMAND]` | Analyze user text for durable identity facts (auto-saved) or preference/rule updates (queued as proposal). |
| `eve_memory_resolve_proposal` | `[ON-DEMAND]` | Approve or dismiss a pending auto-curated memory proposal. |
| `eve_memory_distill_session` | `[ON-DEMAND]` | Distill non-verbatim insights from ephemeral session turns into memory.db and optionally purge stored raw conversation logs. |
| `eve_context_list` | `[ON-DEMAND]` | List saved Project/Venture/Story/Website context briefs and Deck-Workspace folders that can be attached or detached. |
| `eve_context_save` | `[ON-DEMAND]` | Create or update a reusable Project/Venture/Story/Website Context Brief for Eve itself (either from a guided conversation with the user or extracted from files/folders) and optionally attach it to the active chat. |
| `eve_context_attach` | `[ON-DEMAND]` | Attach an existing Context Brief by slug to the active chat, or detach context (detach=true or empty slug) to return to General Mode. |
| `eve_context_delete` | `[ON-DEMAND]` | Delete a saved Project Context Brief by slug. |
| `eve_desk_list` | `[ON-DEMAND]` | List all governed venture Desks (Moggy, Loptr, Oyelo, Campeona, Monday, Friday, NSFW + custom Desks). |
| `eve_desk_save` | `[ON-DEMAND]` | Create or update a venture Desk (name, venture, purpose, writing, nsfw_allowed, outbound_requires_approval, per_day_usd, attach_eitri_workspace). |
| `eve_desk_delete` | `[ON-DEMAND]` | Remove a venture Desk by slug or name (can remove default or custom Desks). |
| `eve_desk_attach` | `[ON-DEMAND]` | Attach an active venture Desk by slug, or pass empty slug to switch back to General Mode. |

### `model_arena` (17 tools)

| Tool | Mode | Description |
|---|---|---|
| `eve_arena_select` | `[ON-DEMAND]` | Select the best AI tier arm via Thompson Sampling + 0.20 exploration floor from recorded Model Arena outcomes. |
| `eve_arena_record` | `[ON-DEMAND]` | Record a Model Arena trial / approval verdict (ok\|worse\|rejected_safety) for a tier/model arm. |
| `eve_arena_stats` | `[ON-DEMAND]` | Return per-tier Model Tournament win rates, trial counts, and live Thompson posterior weights. |
| `eve_arena_duel` | `[ON-DEMAND]` | Run AI model tiers head-to-head on a prompt and record telemetry for human comparison. |
| `eve_agent_profile_list` | `[ON-DEMAND]` | List Agent Tournament profiles (Champion vs. Challengers, prompt genomes, tier, temperature, tool scopes). |
| `eve_agent_routing_configure` | `[ON-DEMAND]` | Get or set everyday Agent Profile routing mode: 'specialist' (default task-matched), 'champion', or 'baseline'. |
| `eve_agent_evolve_challenger` | `[ON-DEMAND]` | Analyze recent human Thumbs-Down and worse failure rows to generate an improved Challenger profile. |
| `eve_agent_profile_save` | `[ON-DEMAND]` | Create or update an Agent Profile contender for the Agent Tournament. |
| `eve_agent_promote` | `[ON-DEMAND]` | Promote a winning challenger Agent Profile to become Eve's active Champion. |
| `eve_agent_tournament_select` | `[ON-DEMAND]` | Select an Agent Profile via Thompson Sampling over recorded Agent Tournament trials. |
| `eve_agent_tournament_record` | `[ON-DEMAND]` | Record a trial outcome and verdict (ok\|worse\|rejected_safety) for an Agent Profile. |
| `eve_error_incidents` | `[ON-DEMAND]` | List recent structured Error ID incidents classified by fault_domain (agent_fault, code_bug, host_limit, external_transient). |
| `eve_agent_tournament_stats` | `[ON-DEMAND]` | Return per-agent win rates, verifier pass rates, Thompson weights, active champion, and paired promotion gates. |
| `eve_agent_tournament_run` | `[ON-DEMAND]` | Run Champion vs. Challenger Agent Profiles head-to-head with tools enabled and deterministic verification. |
| `eve_agent_blind_duel_vote` | `[ON-DEMAND]` | Vote winner (A or B) on a pending Blind A/B Challenger vs Champion duel. |
| `eve_agent_category_config` | `[ON-DEMAND]` | Configure per-category VLM auto-promotion or roll back a category Champion. |
| `eve_arena_scorecard` | `[BG-WORKFLOW]` | Summarize per-tier win rates, median TTFT speed, KV cache hit rate, and external API spend for COO telemetry. |

### `progress_tracker` (10 tools)

| Tool | Mode | Description |
|---|---|---|
| `eve_activity_recap` | `[ON-DEMAND]` | Summarize everything done in a time window (`today`, `yesterday`, `last_7d`, `this_month`, `last_month`) across media provenance, pipelines, WIP, schedules, insights & progress logs. |
| `eve_progress_log` | `[BG-WORKFLOW]` | Log a quick Icon+Number or natural-language progress entry (workouts, bench, Monday KPI/skills/automation saved, distribution channels @facebook/@youtube/@substack/@ig/@spotify, sleep, AI study, or local finance) into `~/.eve/progress.db`. |
| `eve_progress_query` | `[BG-WORKFLOW]` | Compare a progress metric across WoW (week-over-week), MoM (month-over-month), or YoY (year-over-year), or return the full minimalist Dashboard card deck. |
| `eve_progress_export_csv` | `[ON-DEMAND]` | Export tracked progress logs to a CSV string and optional local file inside `~/.eve/exports/`. |
| `eve_progress_goal_set` | `[ON-DEMAND]` | Set a Weekly, Monthly, or Yearly pacing target (`week`/`month`/`year`) for any Desk (`loptr`, `moggy`, `oyelo`, `campeona`, `friday`, `eve`, `monday`) or `distribution` channel (`channel_facebook`, etc.). |
| `eve_coo_plan_upsert` | `[ON-DEMAND]` | Create or update a structured venture or personal plan (`loptr`, `oyelo`, `campeona`, `moggy`, `friday`, `monday`) with target dates, milestones, weekly hours, and USD budget. |
| `eve_coo_variance_report` | `[BG-WORKFLOW]` | Compare Planned milestones, hours, and USD budgets vs Actual logged progress across ventures, flagging overdue items and variance. |
| `eve_coo_adapt_plan` | `[ON-DEMAND]` | Propose a self-healing schedule shift when days or milestones slip (`pending` until approved via Canvas or `eve_coo_decide_adjustment`). |
| `eve_coo_decide_adjustment` | `[ON-DEMAND]` | Approve or reject a pending COO schedule adaptation proposal (`decision='approve'\|'reject'`). |
| `eve_coo_briefing` | `[BG-WORKFLOW]` | Return Eve's executive COO briefing (venture variance, pending schedule adaptations, live Ops Board, and external spend). |

### `provider_router` (13 tools)

| Tool | Mode | Description |
|---|---|---|
| `eve_provider_status` | `[ON-DEMAND]` | Inspect Eve's Tier-0 Local (Ollama/MLX), Tier-1 OpenRouter, Tier-2 Gemini/Qwen, and RunPod Dual-Brain readiness. |
| `eve_llm_generate` | `[INTERNAL]` | Run a prompt through Eve's tiered router (tier='auto'\|'local'\|'apple'\|'openrouter'\|'gemini'\|'runpod') with persistent memory and autonomous tool calling. |
| `eve_models_configure` | `[ON-DEMAND]` | Get or update Eve's saved provider mode & per-task model choices (provider_mode, primary_provider, text_provider, image_provider, text_model, gemini_model, local_model, image_model, video_provider, video_model). |
| `eve_models_list` | `[ON-DEMAND]` | List available Text, Image, and Video models from OpenRouter (/models), Local Ollama, Gemini, and Eitri adapters. |
| `eve_openrouter_speak` | `[ON-DEMAND]` | Synthesize natural speech audio via OpenRouter (openai/gpt-audio-mini) to WAV for playback or Apple TTS fallback. |
| `eve_memory_reconcile_session` | `[ON-DEMAND]` | Run bounded end-of-conversation LLM context reconciliation (ADD/MERGE/SUPERSEDE/PROPOSE/NOOP) before closing a thread or app. |
| `eve_behavior_configure` | `[ON-DEMAND]` | Get or update Eve's persisted behavior settings (response_style, persona_vibe, initiative_mode, human_weight, gated, spec_lock, natural_persona, no_unsolicited_project_push, ephemeral_conversations, require_execution_truth, clarify_before_guessing, max_tool_rounds, custom_instructions). |
| `eve_work_queue_list` | `[ON-DEMAND]` | Inspect live Work in Progress jobs (`running`, `queued`, `completed`, `failed`) and auto-clear orphaned queued jobs. |
| `eve_work_queue_cancel` | `[ON-DEMAND]` | Cancel a specific queued/running WIP job (`item_id`) or clear all orphaned `queued` jobs (`cancel_all_queued=true`). |
| `eve_ops_board` | `[ON-DEMAND]` | Return Eve's live COO Ops Board (running jobs, queued work, recent completions/failures, external API spend summary). |
| `eve_runpod_prewarm` | `[ON-DEMAND]` | Predictively wake RunPod Serverless endpoints (`nsfw_llm`, `vlm`, `comfyui`, `wan22`) before generation so cold starts finish early. |
| `eve_ecosystem_status` | `[ON-DEMAND]` | Inspect live Yggdrasil 6-App + Mimir status (Eve, eitri :8815, Bifrost :8794, Mimir :8797, Hovering Lab :8796, Grimnir, Seidr), recent Event Bus activity, and member tool mappings. |
| `eve_ecosystem_event` | `[ON-DEMAND]` | Publish a status/coordination event to the Yggdrasil Event Bus (`~/.eve/ecosystem_events.jsonl`) across Seidr, Grimnir, eitri, Eve, Hovering Lab, Bifrost, or Mimir. |

### `python_sandbox` (1 tools)

| Tool | Mode | Description |
|---|---|---|
| `eve_python_run` | `[ON-DEMAND]` | Execute Python data/math/verification code inside an isolated Seatbelt sandbox (network denied, secrets scrubbed). |

### `remote_gateway` (3 tools)

| Tool | Mode | Description |
|---|---|---|
| `eve_gateway_info` | `[ON-DEMAND]` | Inspect Eve Remote Gateway token path, Tailscale IPv4 address, and active approval/job counts. |
| `eve_request_approval` | `[HUMAN-GATE]` | Queue a human approval/re-roll card (visible in Hovering RelaySlice & Mobile PWA), optionally linked to a media preview path and re-roll action. |
| `eve_resolve_approval` | `[HUMAN-GATE]` | Approve or request a re-roll for a pending approval card. |

### `security_edge` (6 tools)

| Tool | Mode | Description |
|---|---|---|
| `eve_security_status` | `[ON-DEMAND]` | Inspect Air-Gap lock, Open-Weights policy, granted coding folders, and hardware governor. |
| `eve_security_configure` | `[ON-DEMAND]` | Configure Air-Gap lock, Strict Open-Weights Only mode, granted folders, and custom redaction terms. |
| `eve_security_scan_secrets` | `[ON-DEMAND]` | Scan text for API keys, tokens, PEM blocks, or .env secrets and return redacted output. |
| `eve_security_verify_audit` | `[ON-DEMAND]` | Cryptographically verify Eve's Ed25519 + SHA-256 audit hash-chain and Merkle root (pass repair=true to archive broken legacy segment). |
| `eve_security_quarantine_text` | `[ON-DEMAND]` | Strip hidden HTML elements and scan untrusted web/email text for prompt-injection phrases. |
| `eve_security_hardware` | `[ON-DEMAND]` | Inspect macOS CPU load, battery status, and governor mode (`nominal` vs `conserve`). |

### `seidr_bridge` (10 tools)

| Tool | Mode | Description |
|---|---|---|
| `eve_huginn_plan` | `[ON-DEMAND]` | Read a project's compiled SPEC.md, EXECUTION_PLAN.md, budgets, tasks, and .seidr/learning/ANTIPATTERNS.md (accepts path, 'eve', 'eitri', or 'deck:<slug>'). |
| `eve_huginn_status` | `[ON-DEMAND]` | Inspect a project's 5-medium .spec/ summary, deliverables, locked assets, canon rules, and revision ledger via Huginn. |
| `eve_huginn_amend` | `[ON-DEMAND]` | Record a new Spec Revision (vNext) in Huginn before modifying Eve/Eitri code or starting a spec-locked 5-medium creative project. |
| `eve_seidr_verify` | `[BG-WORKFLOW]` | Run SEIDR software architecture checks (layout, state, modularity, zero cross-imports, <=800 lines, flow, antipatterns) for Eve & Eitri codebases. |
| `eve_seidr_learning` | `[ON-DEMAND]` | Read .seidr/learning/ANTIPATTERNS.md, autopsies, and EFFECTS history for a project. |
| `eve_munnin_verify` | `[BG-WORKFLOW]` | Run Munnin read-only 6-layer verification across all 5 mediums (Software, Video, Music/Audio, Images, Written Works — contracts, canon hashes, DSP/LUFS/geometry, UX/mix judge, safety, optional test-run). |
| `eve_munnin_inspect_unit` | `[ON-DEMAND]` | Verify and return Munnin findings filtered to a single isolation unit. |
| `eve_munnin_explain_finding` | `[ON-DEMAND]` | Return detailed expected/actual, locator, and remediation guidance for a Munnin finding ID. |
| `eve_huginn_lock` | `[ON-DEMAND]` | Lock binary files (SHA-256) or canon glossary/banned phrases in Huginn .spec/. |
| `eve_huginn_reconcile` | `[ON-DEMAND]` | Reconcile unrecorded workspace drift in Huginn: mode='revert'\|'adopt-amendment'\|'branch'. |

### `shared_workspace` (18 tools)

| Tool | Mode | Description |
|---|---|---|
| `eve_project_init` | `[ON-DEMAND]` | Initialize or load a unified studio project under ~/Documents/Deck-Workspace/projects/<slug>/ with work/, .history/, eitri links, and Huginn .spec/. |
| `eve_project_status` | `[ON-DEMAND]` | Inspect a unified studio project's work/ files, frozen locks, snapshots, and eitri binder state. |
| `eve_project_freeze` | `[ON-DEMAND]` | Snapshot and freeze (read-only + macOS uchg lock) a human-authored file inside work/ so AI actions never overwrite it. |
| `eve_alra_list` | `[ON-DEMAND]` | List files inside the shared ALRA Studio (SFW) and NSFW external SSD folders. |
| `eve_media_inventory` | `[ON-DEMAND]` | Read-only inventory of generated videos, images, storyboards, and audio across SFW (/Volumes/Extreme SSD/ALRA Studio) and NSFW (/Volumes/Extreme SSD/NSFW) with duration, resolution, prompt provenance, and RunPod USD costs. |
| `eve_computer_read` | `[ON-DEMAND]` | Strictly READ-ONLY inspection (list, search, meta, read_text) of approved Main Mac folders (Desktop, Documents, Downloads, Movies, Pictures, Music, projects) and Extreme SSD without modifying or deleting any files. |
| `eve_alra_read` | `[ON-DEMAND]` | Read a text/config/script file inside the shared ALRA Studio folder (/Volumes/Extreme SSD/ALRA Studio). |
| `eve_alra_write` | `[HUMAN-GATE]` | Create or update a file inside ALRA Studio (blocks overwriting human-authored files and queues user approval automatically). |
| `eve_alra_move` | `[HUMAN-GATE]` | Move or rename a file/folder inside ALRA Studio (blocks moving/overwriting authored work and queues approval automatically). |
| `eve_alra_delete` | `[HUMAN-GATE]` | Request deletion of a file/folder inside ALRA Studio (always queues explicit user confirmation first before deleting). |
| `eve_code_inspect` | `[BG-WORKFLOW]` | Read-only inspect or search Eve or eitri source code to review architecture, find bottlenecks/inefficiencies, or verify behavior. |
| `eve_code_propose_patch` | `[ON-DEMAND]` | Save a standalone proposed code copy, unified diff, and review markdown WITHOUT touching or overwriting existing repo source files. |
| `eve_code_test_patch` | `[BG-WORKFLOW]` | Dry-run syntax, QA slice isolation, and pytest on a proposed file copy inside an isolated temp sandbox WITHOUT editing repo files. |
| `eve_spec_draft` | `[ON-DEMAND]` | Draft a Huginn-style spec proposal markdown copy for review without altering live .spec/. |
| `eve_local_ai_guide` | `[ON-DEMAND]` | Read exact prompting syntax, resolution rules, and constraints for LUSTIFY! v2.0, Wan2.2 I2V, Qwen2.5, Kokoro, ACE-Step, and Eitri post tools. |
| `eve_alra_organize_audit` | `[BG-WORKFLOW]` | Audit ALRA Studio via Grimnir for exact/near duplicates, loose REF_ leftovers, and unfiled files without touching human-authored files, queuing approval cards for suggested moves/trash. |
| `eve_alra_clean_broken` | `[BG-WORKFLOW]` | Scan ALRA Studio (Extreme SSD) for corrupt/truncated PNG/JPEG images, unplayable/moov-less MP4 videos, and AppleDouble ._* sidecars, and move them safely to ALRA .Trash or delete verified stubs cleanly. |
| `eve_alra_organize_covers` | `[BG-WORKFLOW]` | Organize all loose category files into named subfolders with 1 cover.png + Finder folder icon across ALRA Studio and NSFW (categories, projects, and root folders). |

### `skills_forge` (12 tools)

| Tool | Mode | Description |
|---|---|---|
| `eve_skill_propose` | `[ON-DEMAND]` | Save a candidate reusable skill note into `$EVE_HOME/skills/candidates/<id>.json` for paired evaluation. |
| `eve_skill_evaluate` | `[ON-DEMAND]` | Run paired A/B evaluation (baseline vs candidate skill) with optional verifier before promoting. |
| `eve_skill_promote` | `[ON-DEMAND]` | Promote a verified skill note into `$EVE_HOME/skills/<id>.md` with SHA-256 + Ed25519 manifest signature. |
| `eve_skill_edit` | `[ON-DEMAND]` | Edit a candidate or promoted skill's title, guidance, task_type, or enabled state and re-sign manifest if promoted. |
| `eve_skill_delete` | `[ON-DEMAND]` | Delete a candidate skill and/or remove a promoted signed skill cleanly from manifest. |
| `eve_skill_crystallize` | `[ON-DEMAND]` | Crystallize a successful chat turn into a reusable candidate skill (optionally promoting immediately). |
| `eve_skill_list` | `[ON-DEMAND]` | List verified promoted skills and pending candidates, verifying Ed25519 + SHA-256 integrity. |
| `eve_skill_read` | `[ON-DEMAND]` | Read the full signed markdown SOP of a promoted skill by skill_id after discovering it with eve_skill_list. |
| `eve_help_search` | `[ON-DEMAND]` | Offline ($0.00) search across Eve, Eitri, Grimnir, SEIDR/Huginn/Munnin, and Hovering docs & FAQ. |
| `eve_agents_skill_list` | `[ON-DEMAND]` | List Antigravity-compatible `.agents/skills/*/SKILL.md` and `.agents/rules/*.md` inside Eve or a sibling ecosystem repo (read-only). |
| `eve_agents_skill_read` | `[ON-DEMAND]` | Read a `.agents/skills/<id>/SKILL.md` or `.agents/rules/<id>.md` SOP from Eve or a sibling ecosystem repo. |
| `eve_guide` | `[ON-DEMAND]` | Deterministic offline ($0.00) interactive Guide: browse or search FAQ, Glossary, and How-To recipes, answer common questions, and get Next-Step recommendations. |

### `tasks_schedules` (12 tools)

| Tool | Mode | Description |
|---|---|---|
| `eve_task_create` | `[ON-DEMAND]` | Create a personal Eve task item (todo or executable agent prompt). |
| `eve_task_list` | `[ON-DEMAND]` | List Eve tasks and schedules. |
| `eve_task_update` | `[ON-DEMAND]` | Update task status (pending\|running\|done\|failed), title, or prompt. |
| `eve_task_delete` | `[ON-DEMAND]` | Delete a task by task_id. |
| `eve_schedule_create` | `[ON-DEMAND]` | Create a recurring, cron, or event-triggered automation with optional SHA-256 delta-skip on watch_path or watch_url. |
| `eve_schedule_update` | `[ON-DEMAND]` | Update an existing schedule (title, goal, interval, cron_expr, event_source, watch targets, tool, max_runs, enabled) and optionally run it now. |
| `eve_event_emit` | `[ON-DEMAND]` | Emit a named event into guarded event-trigger recipes with cooldown + max_runs caps. |
| `eve_schedule_list` | `[ON-DEMAND]` | List all configured Eve schedules and last run telemetry. |
| `eve_schedule_run` | `[ON-DEMAND]` | Execute a schedule immediately (honoring SHA-256 delta-skip when watch target is unchanged unless force=true). |
| `eve_schedule_delete` | `[ON-DEMAND]` | Delete a schedule by schedule_id. |
| `eve_schedule_tick` | `[BG-WORKFLOW]` | Run any due enabled schedules right now (honoring SHA-256 delta-skip). |
| `eve_setup_continuous_ops` | `[ON-DEMAND]` | Configure idempotent recurring schedules for Cloudflare R2 backup sync and Agent Tournament self-audit. |

### `time_travel` (4 tools)

| Tool | Mode | Description |
|---|---|---|
| `eve_checkpoint_create` | `[ON-DEMAND]` | Create a non-destructive SHA-256 snapshot checkpoint of a project's `work/` folder. |
| `eve_checkpoint_list` | `[ON-DEMAND]` | List saved checkpoints for a project workspace. |
| `eve_checkpoint_diff` | `[ON-DEMAND]` | Compare a project's live `work/` directory against a saved checkpoint_id. |
| `eve_checkpoint_restore` | `[ON-DEMAND]` | Non-destructively restore modified/deleted text/binary files from a checkpoint (creates a pre-restore backup first). |

### `training_export` (1 tools)

| Tool | Mode | Description |
|---|---|---|
| `eve_training_export` | `[ON-DEMAND]` | Export approved memories, verified skills, and winning Agent/Model Tournament runs to MLX LoRA SFT/RFT JSONL. |

### `web_browser` (5 tools)

| Tool | Mode | Description |
|---|---|---|
| `eve_web_search` | `[BG-WORKFLOW]` | Search public web results or current news headlines (blocked automatically when Zero-Trust Air-Gap Mode is enabled). |
| `eve_web_browse` | `[BG-WORKFLOW]` | Fetch a public webpage with SSRF protection + HTML/prompt-injection quarantine scrubbing. |
| `eve_web_interact` | `[BG-WORKFLOW]` | Operate either (1) the user's live Bifrost v2.3.1 desktop browser on Main (`engine='live_browser'`, `:8794`) to assist the user directly (`capabilities`, `state`, `list_tabs`, `new_tab`, `navigate`, `reload`, `back`, `forward`, `close_tab`, `select_tab`, `set_split`, `dock_pane`, `drop_tab_to_grid`, `switch_desk`, `toggle_shield`, `toggle_keep_login`, `reader_mode`, `clip_to_vault`, `send_to_eitri`, `watch_overnight`, `ask_eve`, `sleep_tabs`, `extract`, `elements`, `click`, `hover`, `fill`, `type`, `press`, `wait_selector`, `scroll`, `screenshot`), OR (2) Eve's isolated headless browser on Dispatch (`engine='auto'` -> `mimir` pooled WebKit `:8797` first, with Playwright CDP fallback) for Eve's own background scraping/research/automation (`navigate`, `click`, `hover`, `fill`, `type`, `press`, `select`, `upload`, `scroll`, `extract`, `elements`, `screenshot`, `export_pdf`, `export_cookies`, `import_cookies`, `close_session`). |
| `eve_browser_desk` | `[ON-DEMAND]` | Create, list, or append research notes/URLs to a named persistent Browser Desk workspace. |
| `eve_browser_live_context` | `[ON-DEMAND]` | Read, publish, or clear the active native Browser / Safari tab context (URL, title, injection-scrubbed text, elements, private flag). |

### `workflows` (7 tools)

| Tool | Mode | Description |
|---|---|---|
| `eve_workflow_create` | `[ON-DEMAND]` | Create or save a declarative multi-step DAG workflow (or instantiate template `news_country_podcast`). |
| `eve_workflow_run` | `[BG-WORKFLOW]` | Execute a saved DAG workflow by workflow_id with topological ordering, retries, fanout_loop & state checkpointing. |
| `eve_workflow_list` | `[ON-DEMAND]` | List saved declarative workflows and enabled/paused state. |
| `eve_workflow_pause` | `[ON-DEMAND]` | Pause or resume a saved workflow by workflow_id. |
| `eve_workflow_runs` | `[ON-DEMAND]` | Read recent execution history and outputs for a workflow_id. |
| `eve_stock_index_scan` | `[BG-WORKFLOW]` | Index `/Volumes/Extreme SSD/ALRA Studio/Stock_Library/stock_index.json` using filename/folder/IPTC/EXIF keywords ($0, zero VLM calls). |
| `eve_stock_pick` | `[BG-WORKFLOW]` | Deterministically pick best matching Stock_Library asset by tags, country & category with zero VLM calls. |

