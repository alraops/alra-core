# NOW — Active Focus & Sprint Priorities

> **Updated:** `2026-12-26` · Keep this file short (read alongside `README_AI_HANDOFF.md` at the start of every new single-task chat).

## Top 3 Active Priorities
1. **Shipping & Distribution (`ALRA v5.0`):** Push real public outputs across `MOGGY` (slow-living content), `OYELO` (free audio news), and `PODIO` (women's sports audio-first) instead of unshipped private drafts.
2. **Production Studio Reliability (`eve v1.197.2` + `eitri v2.112.21` + `RunPod`):** Extracted and wired 46 MakeHuman/MPFB2 community packs (`374` `.mhclo` outfits/shoes/lingerie/accessories, `45` hairstyles, `78` realistic/fantasy/explicit UV skins, `100` `.bvh` poses) into primary `ALRA Studio/mpfb_user_data/data/` and `eitri` `3D Pose` `<optgroup>` catalogs (`blender_character_gen.py` + `puppet-3d-mannequin.js?v=28`), optimized `list_3d_models_action` (`3157ms -> 59ms`) + cached catalog lookup (`0.03ms` warm), and replaced tight 60fps WebGL idle looping with demand-driven `wakeRender()` + `eitri_HEARTBEAT` yielding to stop `8820` WKWebView Freeze Watchdog trips (`53 passed` pytest, Munnin `100.0` / `0` findings, Huginn blessed `v2.112.21`, live browser verified). Building on `v2.112.20` (`normalize_shots` preservation, cloth normal-offset, 2D rotation handle, `7` male partner poses, and `983` LUSTIFY cutouts). Next: sync `eve` to Dispatch when ready.
3. **Ecosystem & Session Workflow Hygiene:** Operate on **1 Task = 1 Fresh Chat** anchored on Git-tracked `README_AI_HANDOFF.md` files, keeping WIP clean (finish/merge `Hovering` `v1.147.0` WIP cleanly when resuming `Hovering`).

## Active Uncommitted / In-Flight WIP Note
- **`Hovering` (`v1.0.8` -> `v1.147.0` spec WIP):** Has active uncommitted changes (`nemo-mascot` animated mascot & UI updates) — do not overwrite or reset without reviewing first.
- **`eitri`:** `.seidr/learning/EFFECTS.jsonl` has local telemetry delta (left unstaged).
