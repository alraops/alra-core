---
trigger: model_decision
description: ALRA LLC OS v5.0 entity firewalls, Distribution > Drafting priority, storage separation, and fresh-chat handoff rules.
---

# ALRA Ecosystem Rules (`v5.0`)

1. **Distribution > Drafting:** Creative and technical work is only done when shipped to a real public audience (`MOGGY`, `OYELO`, `Campeona`, `LOPTR`), never left indefinitely in local drafts.
2. **Strict Entity & Wing Firewalls:**
   - Never mix `MONDAY` (Figma day job) with `ALRA LLC` repos or files.
   - Never mix `NSFW` (`/Volumes/Extreme SSD/NSFW/`) with `ALRA Studio/` (`/Volumes/Extreme SSD/ALRA Studio/`).
   - Keep `Trickster` (Fiction) and `Loopean` (Non-Fiction / Video Essays) as separate, unmerged wings under `LOPTR`.
   - Keep `FRIDAY` financial data strictly local in `~/.eve/progress.db`.
3. **Shoestring Compute Priority:** Tier 1 Local Deterministic (`Eitri`, `Kokoro`, `Grimnir`, `SEIDR`) -> Tier 2 Local AI (`Dispatch` / idle `Main`) -> Tier 3 Cloud / `RunPod` (`$15.00` cap, scale-to-zero).
4. **Handoff & Secret Hygiene:** Update the target repo's `README_AI_HANDOFF.md` and `ALRA-core/` (`README_AI_HANDOFF.md` §8, `NOW.md`, `DECISIONS.md`) after meaningful work. Never store API keys, tokens, or secrets in Git (`~/.eve/env-vars-copy.txt` stays `0600` outside Git).
5. **Yggdrasil 6-App Lockstep Contract:** The **Yggdrasil** ecosystem comprises strictly `Seidr`, `Grimnir`, `eitri` (`:8815`), `Eve` (`Dispatch :8787`), `Hovering Lab` (`:8796`), and `Bifrost` (`:8794`) — **never published `Hovering` (`:8793`)**. Follow [`YGGDRASIL_ECOSYSTEM_CONTRACT.md`](../../YGGDRASIL_ECOSYSTEM_CONTRACT.md): whenever any of the 6 apps changes a port, schema, MCP tool, event payload, or protection rule, update all dependent sibling consumers in lockstep without merging codebases and verify with `python3 ALRA-core/scripts/verify_yggdrasil_contracts.py --live`.
