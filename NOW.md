# NOW — Active Focus & Sprint Priorities

> **Updated:** `2026-12-26` · Keep this file short (read alongside `README_AI_HANDOFF.md` at the start of every new single-task chat).

## Top 3 Active Priorities
1. **Shipping & Distribution (`ALRA v5.0`):** Push real public outputs across `MOGGY` (slow-living content), `OYELO` (free audio news), and `PODIO` (women's sports audio-first) instead of unshipped private drafts.
2. **Production Studio Reliability (`eve v1.197.2` + `eitri v2.112.10` + `RunPod`):** Shipped MPFB2 System Asset Packs (eyes, lashes, brows, hair, skins, clothes) on `/Volumes/Extreme SSD/ALRA Studio/mpfb_user_data/`, headless Blender character builder & morph baker (`storyboard.generate_blender_character` + external MakeHuman UV skins with `neutralTint` color/brightness preservation + `Native UV` reset), pure `#ffffff`/`#18181b` swatches + `Bright` (`-50%..+50%`) slider, Right Sidebar live `syncActiveTint` proxy/mannequin sync, click-anywhere multi-actor 3D switching (`_collectBodyTargets` + numbered HUD pills), mutually exclusive `Pose Limbs` (3-ring RGB joint rotation wheels + `Dots` toggle) vs `✥ Move Body` (labeled `X`/`Y`/`Z` sprite arrows + Gold `XZ` ring + `VIEW` corner gyro), live `Soften` UV-to-clay slider, exact skin-sampled proxy color/roughness sync (`_sampleMapSkinRgb01`), balanced `Super Buff`/`Hyper Hulk` leg proportions (`--mode build-buff-trio`), `hair_style`/`hair_color` live-poll preservation on `Gen Scene`, `v=83` WKWebView cache bump, and completed `expand_360_packs.py` (`936 / 936` cutouts, `0` errors, `$4.5094` total; `53` eitri + `10` eve tests passing, Munnin `0` findings, Huginn blessed `v2.112.10`, live WebGL verified). Next: sync `eve` to Dispatch when ready.
3. **Ecosystem & Session Workflow Hygiene:** Operate on **1 Task = 1 Fresh Chat** anchored on Git-tracked `README_AI_HANDOFF.md` files, keeping WIP clean (finish/merge `Hovering` `v1.147.0` WIP cleanly when resuming `Hovering`).

## Active Uncommitted / In-Flight WIP Note
- **`Hovering` (`v1.0.8` -> `v1.147.0` spec WIP):** Has active uncommitted changes (`nemo-mascot` animated mascot & UI updates) — do not overwrite or reset without reviewing first.
- **`eitri`:** `.seidr/learning/EFFECTS.jsonl` has local telemetry delta (left unstaged).
