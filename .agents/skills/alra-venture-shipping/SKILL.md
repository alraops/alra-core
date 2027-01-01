---
name: alra-venture-shipping
description: >-
  Distribution-first shipping playbook for ALRA OS v5.0 incubating media ventures and studio wings
  (MOGGY, OYELO, Campeona, LOPTR Trickster & Loopean). Use when creating, polishing, hosting, or
  verifying public releases across Cloudflare, ElevenLabs, alra-studio, Eve workflows, and /browser.
---

# ALRA Venture Shipping Playbook (`v5.0`)

Use this runbook whenever shipping a public release for **MOGGY**, **OYELO**, **Campeona**, or **LOPTR** (`Trickster` / `Loopean` / software).

## 1. Pick the Right Lane & Desk
- **`MOGGY` (`MOGGY.studio/`):** Slow living, rest, sleep audio, calm publications (`4h/wk`, `4` releases/mo). Keep tone unhurried and low-stimulus.
- **`OYELO` (`eve` `news_country_podcast` workflow / feeds):** Free, zero-paywall AI-assisted audio news (`4h/wk`, `12` editions/mo). Verify RSS source attribution and voice clarity.
- **`Campeona` (legacy aliases `podio`, `callisto`):** Women's sports audio-first media (`4h/wk`, `6` episodes/mo).
- **`LOPTR` (`LOPTR.co/`, `Trickster.co/`, `loopean-relay/`):** Keep `Trickster` (fiction) and `Loopean` (non-fiction) branding, feeds, and folders strictly separate.

## 2. Production & Hosting Stack (Zero Waste)
1. **Generate / Polish Assets Locally First (`$0.00`):**
   - Use `alra_studio_*` MCP tools or Eve (`eve_tool_call` via `agy-eve-bridge`) for Eitri DSP/soundscapes, Kokoro TTS (`bf_emma` / `ef_emma`), OpenPose storyboards, and NLE mastering.
   - Escalate to `elevenlabs` MCP, `gemini-api`, or `RunPod` only when local quality cannot meet the release bar.
2. **Publish to Public Surfaces (`cloudflare`):**
   - Use `cf-cli` / `frameworks-on-cloudflare` / `workers-development` for static sites, RSS podcast feeds, and audio players (`latest/` + `archive/`).
3. **Verify Live Output (`/browser` + `Chrome DevTools`):**
   - Always check the live public URL (audio playback, links, mobile viewport, metadata) with the `browser` subagent before marking the release shipped.
4. **Log Public Shipment:**
   - Record the release in `~/.eve/progress.db` (`eve_progress_log` with `metric_id="shipped_public"`, `entity_slug=<desk>`) so the Sunday Review reflects real public output.
