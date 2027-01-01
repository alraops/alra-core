# Eve COO, Learning, Plot & Multi-Venture Automation Specs (ALRA v5.0)

> **Status:** Spec Draft (No runtime code modified yet) · **Date:** `2026-12-31`  
> **Companion Inventory:** [TOOL_INVENTORY_ALRA_V5.md](file:///Users/Main/projects/Advanced%20Vibe%20Coding/ALRA-core/TOOL_INVENTORY_ALRA_V5.md)  
> **Governance:** Every `eve` or `eitri` code change below must begin with `huginn_amend`, honor vertical-slice zero cross-imports + `<= 800` lines/file, pass `qa_test_runner.py` + `seidr verify` + `munnin_verify`, and finish with `huginn_bless`.

---

## 1. Eve Central COO Engine (`eve/slices/progress_tracker/coo_plans.py`)

Upgrades the existing SQLite `coo_plans` / `coo_adjustments` engine in `~/.eve/progress.db` from isolated venture tracking into a cross-venture COO brain answering: *where we are, where we're going, deadlines, next concrete action, unstarted vs. active work, success metrics, cross-venture dependencies, synergies, and cross-promotion.*

### 1.1 Schema Upgrades (`~/.eve/progress.db`)
1. **Rich Milestone Schema (`coo_plans.milestones_json`):**
   - Replace bare `done: bool` with:
     ```json
     {
       "id": "m_oyelo_player",
       "title": "Ship OYELO audio-first queue & source links",
       "status": "todo | in_progress | blocked | done",
       "due_date": "2027-01-10",
       "est_hours": 4.0,
       "next_action": "Add playlist queue + attribution chips to web_studio.news_podcast_player",
       "blocked_by": ["node:mimir_scrape"],
       "success_metric": {"metric_id": "shipped_public", "target_value": 12, "window": "month"}
     }
     ```
2. **New Table `coo_synergies` (Dependency, Shared-Pipeline & Cross-Promo Graph):**
   ```sql
   CREATE TABLE IF NOT EXISTS coo_synergies (
     id TEXT PRIMARY KEY,
     source_entity TEXT NOT NULL,   -- e.g. 'oyelo', 'moggy', 'loptr', 'hovering'
     target_entity TEXT NOT NULL,   -- e.g. 'campeona' ('callisto'), 'moggy_shop'
     relation_type TEXT NOT NULL,   -- 'depends_on' | 'shares_pipeline' | 'cross_promotes' | 'monetizes_via'
     mechanism TEXT NOT NULL,       -- concrete link: e.g. 'YouTube end-screen + pinned comment -> sleep mask Shopify URL'
     metric_hook TEXT DEFAULT '',   -- e.g. 'utm_source=oyelo_podcast'
     status TEXT DEFAULT 'active',  -- 'planned' | 'active' | 'paused'
     updated_at REAL NOT NULL
   );
   ```
3. **New Tool `eve_coo_synergy_upsert` & Upgraded `eve_coo_briefing`:**
   - Returns **4 deterministic blocks** per `briefing` call (skipping walled `monday` unless `include_monday=true`):
     1. **Venture Pulse:** `% milestones done`, **Not Started** count, **Active** count, **Overdue**, `next_action`, and `weekly_hours_actual vs. target`.
     2. **Sustainable Cadence Check (`FRIDAY` guard):** Flags if daily deep-work streak exceeds sustainable cap (`default_max_daily_hrs=10`) or if health/learning minimum (`workout_min`, `sleep_hrs`, `ai_study_min`) dropped below floor — encouraging daily craft longevity rather than burnout/retirement grind.
     3. **Success Metric Variance:** Compares `success_metric.target_value` against live `metric_logs` + `analytics_ingest`.
     4. **Cross-Venture Synergy & Promo Prompts:** Surfaces active `cross_promotes` / `shares_pipeline` hooks (e.g., *"OYELO Episode #12 ready -> insert 10s Campeona spotlight promo; Campeona app shares same OTA JSON schema"*).

---

## 2. Continuous Learning Module (`slices/learning_digest/` + `progress_tracker`)

Supports daily curation on **AI/open-weights**, **finance/business independence**, **directing/cinematography/design**, and custom topics—delivered as short readable + optional audio briefings (`0` clutter in main chat).

### 2.1 Components
- **Store (`~/.eve/learning_topics.json`):** `topic_id`, `label`, `sources` (RSS/arXiv/blogs/podcasts), `cadence` (`daily | 3x_week | weekly`), `max_minutes` (default `8`), `entity_link` (`friday | hovering | loptr | oyelo`).
- **Tools:**
  - `eve_learn_topic_upsert`: Add/edit/remove learning tracks and curated source URLs.
  - `eve_learn_digest_run`: Runs headless DAG (`mimir_scrape`/`fetch_rss` -> `composite_summarize` via Gemini SFW backup -> saves Markdown note to Vault/Eitri + optional Kokoro/Edge TTS `.mp3` -> logs `ai_study_min` / `reading_min` on user completion).
- **Zero-Hustle Framing:** Tracks mastery streaks & takeaways saved, never punitive alerts.

---

## 3. Plot, Beat & Director Tracker (`eve` <-> `eitri/slices/writing/`)

Bridges Eitri's existing `writing` actions (`writer.manage`, `writer.world_codex`, `writer.narrative_loom`, `story.canon_check`, `story.continuity_audit`) with a live cross-medium Plot Board visible to Eve COO.

### 3.1 Canonical Project Plot File (`<project>/work/plot_board.json`)
- **Entities:** `arcs[]` (`id`, `name`, `medium`: `book | comic | film | game`, `status`), `beats[]` (`act`, `sequence`, `summary`, `pov_character`, `emotional_shift`, `status`: `outline | drafted | revised | shot_locked`), `open_threads[]` (`setup_beat`, `payoff_beat`, `resolved: bool`), `canon_rules[]`.
- **Tools (`eve_plot_board` in `eitri_bridge`):**
  - `op="status" | "upsert_beat" | "add_thread" | "resolve_thread" | "audit_plot_holes"`
  - Automatically runs `story.canon_check` + `story.continuity_audit` read-only on chapter edits and pushes blocker count (`unresolved_threads`, `stalled_act`) up into `eve_coo_briefing`.
  - Connects beats directly to `storyboard.stage_scene` (visual direction) and `game.architect` / `writer.narrative_loom` (branching interactive scripts).

---

## 4. Headless Venture Workflow Pipelines (`eve/slices/workflows/`)

### 4.1 Core Shared Nodes (`eve/slices/workflows/nodes_media.py`)
1. **`mimir_scrape`:** Calls Dispatch `Mimir` (`:8797`) for JS-rendered pages -> strips prompt-injection HTML (`eve_security_quarantine_text`) -> computes SHA-256 over normalized article body; short-circuits at `$0` if hash matches last run.
2. **`composite_summarize`:** Groups multi-outlet items by topic (`cluster_stories_by_outlet`) -> routes ONE batched prompt to Gemini (`task_type="research"`, **SFW only**) returning strict JSON:
   - `headline`, `spoken_script`, `public_summary` (concise), `seo_summary` (backend metadata/JSON-LD), `emotion_tag` (`upset | surprised | happy | serious | celebrating`), `subject_tags[]`, and `sources[]` (`[{outlet, title, url, published_at}]`).
3. **`tts_render` (Replaces single-voice assumption):**
   - Keeps `🍑`/`☕` **strictly untouched** as the sole NSFW/SFW routing triggers.
   - Adds `engine` (`kokoro | edge_neural | chatterbox_turbo`) + `pitch_semitones` (`-6.0..+6.0` via `ffmpeg`/`rubberband` formant-safe filter) + `lang_code` (`en | es | es-MX | es-ES`).
   - Allows OYELO/Campeona Spanish runs to use `edge_neural` (`es-MX-DaliaNeural` / `es-MX-JorgeNeural` / `es-ES-*`) immediately alongside speed/pitch tuning, or multi-speaker local Spanish Kokoro once extra `.bin` voices are installed.
4. **`pick_labeled_asset` Upgrade (`eve/shared/stock_library.py` + `cc0_ingest`):**
   - Adds `eve_stock_ingest_commons` (fetches CC0 / public-domain / Wikimedia Commons portraits & scenes with stored `license` and `attribution_text`) and extends `stock_index.json` schema with `subject`, `emotion` (`upset | surprised | happy | serious | celebrating`), and `situation[]` tags.
   - `$0` deterministic matching scores `country + subject + emotion + situation` (zero VLM calls during publish).
5. **`web_publish` (`cf` CLI / Worker API) + `health_verify`:**
   - Pushes `latest/edition.json`, audio `.mp3`, RSS XML, and updated static/D1 assets to Cloudflare Pages/Workers/R2 using `cf` CLI.
   - Runs Mimir headless check against live URLs (`HTTP 200`, zero console errors, `<audio>` playable duration > 0, valid attribution `<a href>` links, `<meta>`/`JSON-LD` SEO tags present via `seo-auditor/`).

### 4.2 Venture-Specific Pipeline Specs
- **`OYELO` (Free Audio-First News):**
  - `mimir_scrape` + `fetch_rss` -> `composite_summarize` -> `pick_labeled_asset` (emotion-matched CC0 photos) -> `tts_render` + `podcast_stitch` -> `web_studio.news_podcast_player` upgrade (**Play single story** OR **Continuous Podcast Mode**, visible `"Reported by X, Y — Read original ->"` external links, SEO summary stored in `<script type="application/ld+json">` / backend index rather than cluttering UI) -> `dist.podcast_rss` upload -> `node_publish_and_rotate` (end-of-day archive) -> `web_publish` -> `health_verify` -> `analytics_ingest`.
- **`Campeona` (legacy slug `callisto` / fka `PODIO`, Women's Sports):**
  - Inherits entire `OYELO` audio/site/mobile pipeline **plus** two dedicated nodes:
    1. **`sports_scoreboard_sync`:** Fast 5–15 min diff-only poller (sports scores/schedules API + Mimir fallback) writing `scoreboard_live.json` (text/UI only—never triggers TTS).
    2. **`athlete_spotlight_research`:** Weekly workflow scanning rising women athletes -> multi-source timeline & fact verification -> drafts cited long-form biography script into `eitri/writing` -> produces deep-dive `dist.podcast_rss` episode.
- **Cross-Platform Mobile Sync (`OYELO` + `Campeona` iOS & Android):**
  - Shared public JSON + MP3 manifest endpoint (Cloudflare Worker + D1 + R2) consumed by both native **iOS (SwiftUI)** and **Android (Kotlin/Compose or Flutter)** apps so daily editions and live scores update **OTA** without App Store/Play Store binary resubmissions, paired with Fastlane/`xcrun altool` + Play Developer API lanes for binary releases.
- **`MOGGY` (Slow Living, Cats, Sleep & Products):**
  - Orchestrates Eitri `image_cutout` (`cutout.remove_background` BiRefNet for real cat cutouts) + `rain_optics` (`vision.composite` Tokyo window + candle flicker + `vision.sky_rain` + Shinkansen layer + `vision.fast_8h`) + `cinematic_soundscapes` (`soundscape.sleep_master`) -> `dist.youtube_pack` + live YouTube API uploader (behind `approval_gate`).
  - **New Commerce/Sponsor Slice (`commerce_ops`, behind approval gates):** Tracks physical product SKUs/suppliers (e.g., luxury sleep masks), sponsor/affiliate links + automatic FTC disclosure blocks in YouTube descriptions/show notes, and Shopify/Stripe/affiliate revenue ingestion into `progress.db`.
- **`LOPTR` (`Trickster`, `Loopean`, & Politician Brawler) + `Hovering Lab`:**
  - `LOPTR` media/editorial pipelines hook into `eve_plot_board` + Eitri `storyboard_stage`/`press`/`distribution` live uploaders.
  - `LOPTR` Fighting Game extension (`eitri/slices/games/` -> `game.fighter_pack`): adds 2D side-view **hitbox/hurtbox frame table, character-select roster JSON, special-move state machine, and caricature sprite-sheet packer** exporting to HTML5 Canvas + Godot 4.
  - `Hovering Lab`: open-weights packaging & distribution spec (signed `.dmg`/CLI bundles, license/checksum manifests, sponsorship/Stripe Pro checkout—no consulting-hours sales).
- **`FRIDAY` & Walled `MONDAY`:**
  - `FRIDAY`: Apple Health XML/CSV workout & sleep importer + SQLite-local-only personal finance CSV/ledger importer (`is_private_finance=True`, never leaves local machine).
  - `MONDAY`: Strictly air-gapped from `ALRA LLC`; tracks optional Figma internal-tool cheat-sheets, product mastery study, and hours saved via automation locally in `Monday` Desk only.

---

## 5. Gemini SFW-Backup & Peach Persistence Fix Spec (Pending Approval)

1. **Dispatch runtime config (`dispatch@100.112.181.103:~/.eve/resource_prefs.json`):** Change `"offload_mode": "coo"` -> `"auto"` so local Ollama (`Tier 0`) handles routine turns first and Gemini acts strictly as SFW backup when local times out, errors, or heavy reasoning/large context warrants spill.
2. **Persist `peach_mode` past the 16-turn chat window:**
   - Pass `"peach_mode": isPeachModeActive` from [`EveClient.swift`](file:///Users/Main/projects/Advanced%20Vibe%20Coding/eve/swift_app/Sources/EveCoreKit/EveClient.swift#L423-L432) -> [`gateway_app.py`](file:///Users/Main/projects/Advanced%20Vibe%20Coding/eve/slices/remote_gateway/gateway_app.py#L284-L298) -> `is_turn_nsfw_routing_needed(..., explicit_peach_mode=...)` in [`apple_foundation.py`](file:///Users/Main/projects/Advanced%20Vibe%20Coding/eve/slices/provider_router/apple_foundation.py#L325-L345) & [`provider_router/__init__.py`](file:///Users/Main/projects/Advanced%20Vibe%20Coding/eve/slices/provider_router/__init__.py#L421-L427).
   - Keep `🍑` (`peach mode`/`peachy`) and `☕` (`coffee mode`) as the **sole** mode triggers—zero slow AI context-guessing.
3. **Observability & Spend Ledger:**
   - Add missing `on_meta({"tier": "gemini", "model": model, ...})` emission in `provider_router/__init__.py` (`elif chosen == "gemini":`) so UI badges/metrics record Gemini calls accurately.
   - Extend `shared/external_cost_ledger.py` to log Gemini & OpenRouter input/output tokens and estimated USD alongside RunPod spend.
